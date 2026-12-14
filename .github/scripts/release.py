"""发布步骤：保留既有 jfx:package，只调用 v3 工具生成 ZIP 和统一更新清单。"""
import hashlib
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

APP = "network-port-tools"
PLATFORMS = ("windows-x64", "linux-x64", "macos-x64", "macos-arm64")
TOOL = Path("target/update-tools/fx-updater-3.0.0-SNAPSHOT.jar")


def version():
    """POM 是业务版本的唯一来源；标签必须完全一致。"""
    value = ET.parse("pom.xml").getroot().find("{http://maven.apache.org/POM/4.0.0}version").text
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", value):
        raise ValueError("Release requires a stable three-part version in pom.xml")
    tag = os.environ.get("RELEASE_TAG", "")
    if tag and tag != "v" + value:
        raise ValueError(f"Tag {tag} differs from POM version {value}")
    return value


def java(*args):
    subprocess.run(["java", "-jar", str(TOOL), *map(str, args)], check=True)


def current_platform():
    system = {"Windows": "windows", "Darwin": "macos", "Linux": "linux"}[platform.system()]
    arch = {"amd64": "x64", "x86_64": "x64", "arm64": "arm64", "aarch64": "arm64"}[platform.machine().lower()]
    return system + "-" + arch


def collect(key, kind):
    """检查 runner 架构并收集真实产物，不将错误平台/类型的包放入清单。"""
    if key not in PLATFORMS or current_platform() != key:
        raise ValueError("Runner platform does not match package: " + key)
    v = version()
    output = Path("artifacts")
    output.mkdir(exist_ok=True)
    source = Path("target/javafx")
    if kind != "app-image":
        expected = {"windows-x64": ("exe",), "linux-x64": ("deb", "rpm"),
                    "macos-x64": ("dmg",), "macos-arm64": ("dmg",)}
        if kind not in expected[key]:
            raise ValueError("Unsupported native package type")
        system = "darwin" if key.startswith("macos") else key.split("-")[0]
        arch = "arm64" if key.endswith("arm64") else "x86_64"
        name = f"{APP}-{system}-{arch}-{v}.{kind}"
        if not (source / name).is_file():
            raise FileNotFoundError(name)
        shutil.copy2(source / name, output / name)
        return
    if key != "windows-x64":
        raise ValueError("Only Windows publishes a complete image ZIP")
    system = key.split("-")[0]
    root = source / (APP + (".app" if system == "macos" else ""))
    entry = APP + ".exe" if system == "windows" else ("Contents/MacOS/" if system == "macos" else "bin/") + APP
    if not root.is_dir():
        plugin_os = "darwin" if system == "macos" else system
        plugin_arch = "arm64" if key.endswith("arm64") else "x86_64"
        expected = f"{APP}-{plugin_os}-{plugin_arch}-{v}" + (".app" if system == "macos" else "")
        candidates = [p for p in source.iterdir() if p.name == expected and (p / entry).is_file()]
        if len(candidates) != 1:
            raise ValueError("Expected exactly one complete application image")
        candidates[0].rename(root)
    if not (root / entry).is_file():
        raise FileNotFoundError(entry)
    java("metadata", root, APP, v)
    if system == "macos":
        # 元数据先写入再签名；未配置 Apple 证书时使用 ad-hoc 签名，不代表已公证。
        subprocess.run(["codesign", "--force", "--deep", "--sign", "-", "--timestamp=none", str(root)], check=True)
    java("image", root, APP, v, output / f"{APP}-{v}-{key}.zip")


def release_values():
    """只解码 Java 工具生成的规范化 Properties；用户草稿由 Java 正式解析。"""
    def unescape(value):
        def replace(match):
            token = match.group(1)
            if token.startswith("u") and len(token) == 5:
                return chr(int(token[1:], 16))
            return {"n": "\n", "r": "\r", "t": "\t", "f": "\f"}.get(token, token)
        return re.sub(r"\\(u[0-9a-fA-F]{4}|.)", replace, value)

    values = {}
    for line in Path("artifacts/update.properties").read_text(encoding="utf-8").split("\n"):
        key, separator, value = line.partition("=")
        if separator and key in ("app.id", "version", "tag", "notes"):
            values[key] = unescape(value)
    return values


def manifest():
    """全部六个产物齐备后生成 size/sha256；缺包或版本不一致会阻止发布。"""
    v = version()
    source = Path("release-draft.properties").read_text(encoding="utf-8").replace("${project.version}", v)
    draft = Path("target/release-draft.properties")
    draft.parent.mkdir(parents=True, exist_ok=True)
    draft.write_text(source, encoding="utf-8")
    java("manifest", draft, "artifacts", "artifacts/update.properties")
    values = release_values()
    if (values.get("app.id"), values.get("version"), values.get("tag")) != (APP, v, "v" + v):
        raise ValueError("Release identity/version/tag differs from POM")
    if not values.get("notes", "").strip():
        raise ValueError("Release notes cannot be empty")
    checksums = []
    for path in sorted(Path("artifacts").iterdir()):
        if path.is_file() and path.name != "SHA256SUMS":
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            checksums.append(digest.hexdigest() + "  " + path.name)
    Path("artifacts/SHA256SUMS").write_text("\n".join(checksums) + "\n", encoding="utf-8")


if __name__ == "__main__":
    command = sys.argv[1]
    if command == "version":
        print(version())
    elif command == "collect":
        collect(sys.argv[2], sys.argv[3])
    elif command == "manifest":
        manifest()
    elif command == "notes":
        sys.stdout.reconfigure(encoding="utf-8")
        print(release_values()["notes"])
    else:
        raise ValueError("Expected version, collect, manifest or notes")
