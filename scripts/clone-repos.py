#!/usr/bin/env python3
"""Clone all repositories from workspace.yaml into WORK_DIRECTORY (default: work/).

Reads defaults from .env when present; real environment variables override.
No hard dependency on PyYAML: falls back to a simple parser for the
documented repositories format.
"""
import os
import re
import subprocess
import sys


def load_env(path=".env"):
    values = {}
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, _, val = line.partition("=")
                values.setdefault(key.strip(), val.strip())
    except FileNotFoundError:
        pass
    for key in values:
        if key in os.environ:
            values[key] = os.environ[key]
    return values


def load_repositories(path="workspace.yaml"):
    with open(path) as f:
        text = f.read()
    try:
        import yaml
    except ImportError:
        return parse_repositories(text)
    return (yaml.safe_load(text) or {}).get("workspace", {}).get("repositories", [])


def parse_repositories(text):
    # Fallback for systems without PyYAML. Understands the flat format
    # documented in workspace.yaml: "- name: org/repo" plus optional
    # "source:", "host:", "description:" lines at the same indent.
    repos = []
    current = None
    block_indent = None
    for line in text.splitlines():
        stripped = line.split("#", 1)[0].rstrip()
        if not stripped.strip():
            continue
        indent = len(stripped) - len(stripped.lstrip())
        if block_indent is None:
            if re.match(r"\s*repositories:\s*$", stripped):
                block_indent = indent
            continue
        if indent < block_indent:
            block_indent = None
            continue
        item = stripped.strip()
        m = re.match(r"-\s*name:\s*['\"]?([^'\"\s]+)", item)
        if m:
            current = {"name": m.group(1)}
            repos.append(current)
            continue
        m = re.match(r"(\w+):\s*['\"]?(.+?)['\"]?\s*$", item)
        if m and current:
            current[m.group(1)] = m.group(2)
    return repos


def main():
    env = load_env()
    work = env.get("WORK_DIRECTORY", "work")
    gh_user = env.get("GITHUB_USERNAME", "")
    gl_user = env.get("GITLAB_USERNAME", "")
    upstream = env.get("UPSTREAM_REMOTE_LOCAL_NAME", "upstream")
    fork = env.get("FORK_REMOTE_LOCAL_NAME", "origin")
    use_https = env.get("USE_HTTPS", "") not in ("", "0", "false")
    gitlab_host = env.get("GITLAB_HOST", "gitlab.com")

    repos = load_repositories()
    if not repos:
        print("No repositories configured in workspace.yaml.")
        return 1

    os.makedirs(work, exist_ok=True)
    failures = []
    for repo in repos:
        name = repo["name"]
        source = repo.get("source", "github")
        host = repo.get("host", "github.com" if source == "github" else gitlab_host)
        repo_name = name.split("/")[-1]
        dest = os.path.join(work, repo_name)
        if os.path.isdir(dest):
            print(f"  skip {repo_name} (exists)")
            continue
        scheme = "https" if use_https else "git"
        url = f"https://{host}/{name}.git" if use_https else f"git@{host}:{name}.git"
        print(f"  clone {name} -> {dest} ({scheme})")
        if subprocess.run(["git", "clone", "-o", upstream, url, dest]).returncode:
            failures.append(f"{name}: clone from {host} failed (private? typo? no SSH key?)")
            continue
        fork_user = gh_user if source == "github" else gl_user
        if fork_user and fork_user != name.split("/")[0]:
            fork_url = f"https://{host}/{fork_user}/{repo_name}.git" if use_https else f"git@{host}:{fork_user}/{repo_name}.git"
            subprocess.run(["git", "-C", dest, "remote", "add", fork, fork_url])

    if failures:
        print("\nFailures:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("Done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
