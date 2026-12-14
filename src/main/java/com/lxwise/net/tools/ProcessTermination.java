package com.lxwise.net.tools;

import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.concurrent.TimeUnit;

/** 只终止用户明确选择的 PID；普通权限失败后一次性请求系统授权，最终以进程实际退出为准。 */
public final class ProcessTermination {
    private ProcessTermination() {}

    public record Result(int succeeded, Map<Integer, String> failures) {
        public Result { failures = Map.copyOf(failures); }
    }

    /** 应在后台线程调用。系统授权由用户完成，取消授权不会被报告为成功。 */
    public static Result terminate(Collection<Integer> pids) {
        Map<Integer, String> failures = new LinkedHashMap<>();
        Map<Integer, ProcessHandle> pending = new LinkedHashMap<>();
        Set<Long> protectedIds = new HashSet<>();
        protectedIds.add(ProcessHandle.current().pid());
        for (ProcessHandle parent = ProcessHandle.current(); parent.parent().isPresent();) {
            parent = parent.parent().orElseThrow();
            protectedIds.add(parent.pid());
        }
        int succeeded = 0;
        for (int pid : new LinkedHashSet<>(pids)) {
            if (pid <= (CmdConstants.IS_WINDOWS ? 4 : 1) || protectedIds.contains((long) pid)) {
                failures.put(pid, "系统保留进程或本应用自身，不能终止");
                continue;
            }
            ProcessHandle target = ProcessHandle.of(pid).orElse(null);
            if (target == null || !target.isAlive()) { succeeded++; continue; }
            try {
                List<String> command = CmdConstants.IS_WINDOWS
                        ? List.of("taskkill.exe", "/F", "/PID", Integer.toString(pid))
                        : List.of("/bin/kill", "-9", Integer.toString(pid));
                run(command, 15);
                awaitExit(target);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                failures.put(pid, "操作已取消");
                continue;
            } catch (Exception ignored) {
                // 权限不足时由系统授权重试；不根据本地化的输出文本推断成功。
            }
            if (!target.isAlive()) succeeded++; else pending.put(pid, target);
        }
        if (!pending.isEmpty()) {
            String reason = "系统拒绝终止，进程可能受保护";
            try {
                if (Thread.currentThread().isInterrupted()) throw new InterruptedException();
                int code = run(elevatedCommand(pending.keySet()), 120);
                if (code != 0) reason = "管理员授权已取消或系统拒绝操作（退出码 " + code + "）";
                for (ProcessHandle target : pending.values()) awaitExit(target);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                reason = "操作已取消";
            } catch (Exception e) {
                reason = "无法取得管理员权限；请以管理员身份运行，Linux 需安装 polkit/pkexec";
            }
            for (var entry : pending.entrySet()) {
                if (!entry.getValue().isAlive()) succeeded++;
                else failures.put(entry.getKey(), reason);
            }
        }
        return new Result(succeeded, failures);
    }

    /** 参数全部由已验证的正整数 PID 生成，不接受任意脚本或进程名。 */
    private static List<String> elevatedCommand(Set<Integer> pids) {
        String ids = String.join(" ", pids.stream().map(String::valueOf).toList());
        if (CmdConstants.IS_WINDOWS) {
            String script = "$ErrorActionPreference='Stop'; $failed=$false; foreach($id in @("
                    + ids.replace(' ', ',') + ")) { try { Stop-Process -Id $id -Force -ErrorAction Stop } "
                    + "catch { if(Get-Process -Id $id -ErrorAction SilentlyContinue){$failed=$true} } }; if($failed){exit 1}";
            String encoded = Base64.getEncoder().encodeToString(script.getBytes(StandardCharsets.UTF_16LE));
            String outer = "$ErrorActionPreference='Stop'; try { $child=Start-Process powershell.exe "
                    + "-Verb RunAs -WindowStyle Hidden -Wait -PassThru -ArgumentList "
                    + "'-NoProfile','-NonInteractive','-EncodedCommand','" + encoded
                    + "'; exit $child.ExitCode } catch { exit 1223 }";
            return List.of("powershell.exe", "-NoProfile", "-NonInteractive", "-EncodedCommand",
                    Base64.getEncoder().encodeToString(outer.getBytes(StandardCharsets.UTF_16LE)));
        }
        if (CmdConstants.IS_MAC)
            return List.of("osascript", "-e", "do shell script \"/bin/kill -9 " + ids + "\" with administrator privileges");
        List<String> command = new ArrayList<>(List.of("pkexec", "/bin/kill", "-9"));
        pids.forEach(pid -> command.add(Integer.toString(pid)));
        return command;
    }

    private static int run(List<String> command, int timeout) throws Exception {
        Process child = new ProcessBuilder(command).redirectOutput(ProcessBuilder.Redirect.DISCARD)
                .redirectError(ProcessBuilder.Redirect.DISCARD).start();
        try {
            if (!child.waitFor(timeout, TimeUnit.SECONDS)) throw new java.io.IOException("操作超时");
            return child.exitValue();
        } finally {
            if (child.isAlive()) child.destroyForcibly();
        }
    }

    private static void awaitExit(ProcessHandle target) throws InterruptedException {
        try { target.onExit().get(500, TimeUnit.MILLISECONDS); }
        catch (java.util.concurrent.ExecutionException | java.util.concurrent.TimeoutException ignored) {}
    }
}
