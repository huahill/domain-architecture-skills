"""Check a plugin version transition and publish it from a trusted main push."""

import argparse
import json
from pathlib import Path
import re
import subprocess

from scripts import changelog


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def candidate(base, current, text):
    """Return the stable tag to publish, or None for a non-release change."""
    for version in (base, current):
        if not re.fullmatch(changelog.VERSION, version):
            raise SystemExit(f"Invalid plugin version: {version}")
    entries, links = changelog.parse(text)
    if list(entries)[1] != current:
        raise SystemExit(f"Expected {current} as the newest dated changelog entry")
    if base == current:
        return None
    if tuple(map(int, current.split("."))) < tuple(map(int, base.split("."))):
        raise SystemExit(f"Refusing version rollback from {base} to {current}")
    if not links[current].endswith(f"/compare/v{base}...v{current}"):
        raise SystemExit(f"Expected a comparison from v{base} to v{current}")
    return f"v{current}"


def ensure_tag(tag, sha):
    ref = f"refs/tags/{tag}"
    remote = git("ls-remote", "origin", ref, ref + "^{}")
    if not remote:
        git("-c", "user.name=github-actions[bot]",
            "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
            "tag", "-a", tag, sha, "-m", f"Release {tag[1:]}")
        git("push", "origin", f"{ref}:{ref}")
        remote = git("ls-remote", "origin", ref, ref + "^{}")
    refs = {name: oid for oid, name in (line.split() for line in remote.splitlines())}
    if refs.get(ref + "^{}", refs.get(ref)) != sha:
        raise SystemExit(f"Missing or conflicting remote tag {tag}. Expected commit {sha}.")


def publish(tag, sha, body):
    ensure_tag(tag, sha)
    result = subprocess.run(["gh", "release", "view", tag, "--json", "isDraft,tagName"],
                            capture_output=True, text=True)
    if result.returncode == 0:
        release = json.loads(result.stdout)
        if release["isDraft"] or release["tagName"] != tag:
            raise SystemExit(f"Review the existing release for {tag} before retrying")
        print(f"{tag} is already published")
        return
    if "release not found" not in result.stderr.lower():
        raise SystemExit(result.stderr)
    subprocess.run(["gh", "release", "create", tag, "--verify-tag", "--title", tag,
                    "--notes-file", "-"], input=body, text=True, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "publish"])
    parser.add_argument("base")
    args = parser.parse_args()
    manifest = ".claude-plugin/plugin.json"
    base = json.loads(git("show", f"{args.base}:{manifest}"))["version"]
    current = json.loads(Path(manifest).read_text(encoding="utf-8"))["version"]
    text = Path("CHANGELOG.md").read_text(encoding="utf-8")
    tag = candidate(base, current, text)
    if args.command == "check":
        print(f"tag={tag or ''}")
    elif tag:
        publish(tag, git("rev-parse", "HEAD"), changelog.notes(text, tag))


if __name__ == "__main__":
    main()
