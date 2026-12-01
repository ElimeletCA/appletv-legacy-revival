"""Local publication gate. Findings never include matched content."""

import argparse
import hashlib
import ipaddress
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys


# Reviewed exceptions use (repository path, category, SHA-256 of the UTF-8 line).
# Add a comment identifying the public source and why this particular line is safe.
EXCEPTIONS = set()
PATTERNS = {
    "credential": r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:gh[pousr]_[a-z0-9]{20,}|github_pat_[a-z0-9_]{20,}|AKIA[A-Z0-9]{16}|AIza[a-z0-9_-]{30,}|sk-[a-z0-9_-]{24,})\b|https?://[^/\s:@]+:[^/\s@]+@",
    "credential-assignment": r"""\b(?:api[_-]?(?:key|token)|access[_-]?token|client[_-]?secret|password|passwd|cookie|ssh[_-]?user|pairing[_-]?code|ssid|serial[_-]?number|udid|ecid)\s*["']?\s*[:=]\s*["']?(?!(?-i:ATV_HOST|VPS_HOST|VPS_IP|SSH_USER|API_TOKEN)\b|example\b|true\b|false\b|null\b)[a-z0-9][a-z0-9_./+=-]{3,}""",
    "personal-path": r"(?:[A-Z]:[/\\]+Users[/\\]+|/(?:Users|home)/)[\w.-]+",
    "private-infrastructure": r"""(?:https?://|\b(?:host(?:name)?|VPS_HOST|ATV_HOST)\s*[:=]\s*["']?)[\w.-]+\.(?:local|lan|internal|home\.arpa)(?![\w.-])|https?://[^\s/]*(?:dokploy|admin)[^\s/]*\.[^\s/]+""",
    "device-address": r"(?<![\da-f:])(?:[\da-f]{2}[:-]){5}[\da-f]{2}(?![\da-f:])",
}
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}")
IPV4 = re.compile(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])")
IPV6 = re.compile(r"(?<![\w:])(?:[0-9a-f]{0,4}:){2,7}(?:(?:\d{1,3}\.){3}\d{1,3}|[0-9a-f]{0,4})(?![\w:])", re.I)
DOCUMENTATION = tuple(map(ipaddress.ip_network, (
    "192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24", "2001:db8::/32",
)))


def safe_email(value):
    return value.lower().endswith(("@users.noreply.github.com", "@example.invalid"))


def categories(line):
    for category, pattern in PATTERNS.items():
        if re.search(pattern, line, re.I):
            yield category
    if any(not safe_email(email) for email in EMAIL.findall(line)):
        yield "personal-email"
    for regex in (IPV4, IPV6):
        for match in regex.finditer(line):
            prefix = line[max(0, match.start() - 40):match.start()]
            if regex is IPV4 and re.search(
                r'\b(?:version|versión|minimum_ios|sdk_ios)\b[^\d\n]{0,12}$', prefix, re.I
            ):
                continue
            try:
                address = ipaddress.ip_address(match.group())
            except ValueError:
                continue
            if not any(address in network for network in DOCUMENTATION):
                yield "ip-address"
                break


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout


def names(*args):
    return [name for name in git(*args).decode("utf-8").split("\0") if name]


def inspect(path, data):
    p = PurePosixPath(path.lower())
    if (
        set(p.parts) & {".private", ".local", ".ssh", ".venv", "downloads", "extracted", "build", "output"}
        or p.suffix in {".ipsw", ".dmg", ".hfsx", ".sdk", ".pcap", ".pcapng", ".log", ".pfx", ".p12",
                        ".pem", ".key", ".mobileconfig", ".frappliance", ".exe", ".dll", ".zip", ".7z"}
        or re.search(r"(?:^\.env(?:\..*)?$|^id_(?:rsa|ed25519|ecdsa)|credentials|secrets|^config\.local)", p.name)
    ):
        yield (path, 0, "sensitive-path")
        return
    try:
        content = data.decode("utf-8")
        if "\0" in content:
            raise UnicodeError()
    except UnicodeError:
        yield (path, 0, "binary-or-encoding")
        return
    for number, line in enumerate(content.splitlines(), 1):
        digest = hashlib.sha256(line.encode()).hexdigest()
        for category in set(categories(line)):
            if (path, category, digest) not in EXCEPTIONS:
                yield (path, number, category)


def audit(history):
    findings = set()
    for entry in names("ls-files", "--stage", "-z"):
        meta, path = entry.split("\t", 1)
        mode, oid, stage = meta.split()
        if stage != "0" or mode not in {"100644", "100755"}:
            findings.add((path, 0, "unsupported-index-entry"))
            continue
        findings.update(inspect(path, git("cat-file", "blob", oid)))
    for path in names("ls-files", "--cached", "--others", "--exclude-standard", "-z"):
        file = Path(path)
        if file.is_symlink():
            findings.add((path, 0, "symbolic-link"))
        elif file.exists():
            findings.update(inspect(path, file.read_bytes()))
    for role in ("AUTHOR", "COMMITTER"):
        ident = git("var", f"GIT_{role}_IDENT").decode()
        addresses = EMAIL.findall(ident)
        if len(addresses) != 1 or not safe_email(addresses[0]):
            findings.add((f"Git {role.lower()}", 0, "personal-email"))
    if history:
        seen = set()
        for commit in git("rev-list", "--all").decode().splitlines():
            for email in git("show", "-s", "--format=%ae%n%ce", commit).decode().splitlines():
                if not safe_email(email):
                    findings.add((f"Git {commit[:12]}", 0, "personal-email"))
            findings.update(inspect(f"Git {commit[:12]}", git("show", "-s", "--format=%B", commit)))
            for entry in names("ls-tree", "-r", "-z", commit):
                meta, path = entry.split("\t", 1)
                mode, kind, oid = meta.split()
                if (path, oid) in seen:
                    continue
                seen.add((path, oid))
                if kind != "blob" or mode not in {"100644", "100755"}:
                    findings.add((path, 0, "unsupported-history-entry"))
                    continue
                findings.update(inspect(path, git("cat-file", "blob", oid)))
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--history", action="store_true")
    args = parser.parse_args()
    try:
        if git("rev-parse", "--show-prefix").strip():
            raise ValueError()
        findings = audit(args.history)
    except (OSError, UnicodeError, ValueError, subprocess.SubprocessError):
        print("audit_publication.py:0:audit-error", file=sys.stderr)
        return 2
    for path, line, category in sorted(findings):
        print(f"{path}:{line}:{category}")
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
