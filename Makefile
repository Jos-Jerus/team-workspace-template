# Team Workspace Makefile
# Utilities for managing cloned repositories

-include .env

WORK_DIRECTORY ?= work
UPSTREAM_REMOTE ?= $(UPSTREAM_REMOTE_LOCAL_NAME)
FORK_REMOTE ?= $(FORK_REMOTE_LOCAL_NAME)

.PHONY: clone-repos help

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

clone-repos: ## Clone all repositories from workspace.yaml
	@mkdir -p $(WORK_DIRECTORY)
	@echo "Cloning repositories to $(WORK_DIRECTORY)/..."
	@python3 -c "\
	import yaml, subprocess, os;\
	with open('workspace.yaml') as f: ws = yaml.safe_load(f);\
	work = os.environ.get('WORK_DIRECTORY', 'work');\
	gh_user = os.environ.get('GITHUB_USERNAME', '');\
	gl_user = os.environ.get('GITLAB_USERNAME', '');\
	upstream = os.environ.get('UPSTREAM_REMOTE_LOCAL_NAME', 'upstream');\
	fork = os.environ.get('FORK_REMOTE_LOCAL_NAME', 'origin');\
	use_https = os.environ.get('USE_HTTPS', '');\
	for repo in ws.get('workspace', {}).get('repositories', []):\
	    name = repo['name'];\
	    source = repo.get('source', 'github');\
	    host = repo.get('host', 'github.com' if source == 'github' else os.environ.get('GITLAB_HOST', 'gitlab.com'));\
	    repo_name = name.split('/')[-1];\
	    dest = os.path.join(work, repo_name);\
	    if os.path.isdir(dest):\
	        print(f'  skip {repo_name} (exists)');\
	        continue;\
	    if use_https:\
	        url = f'https://{host}/{name}.git';\
	    else:\
	        url = f'git@{host}:{name}.git';\
	    print(f'  clone {name} -> {dest}');\
	    subprocess.run(['git', 'clone', '-o', upstream, url, dest], check=True);\
	    fork_user = gh_user if source == 'github' else gl_user;\
	    if fork_user:\
	        org = name.split('/')[0];\
	        if use_https:\
	            fork_url = f'https://{host}/{fork_user}/{repo_name}.git';\
	        else:\
	            fork_url = f'git@{host}:{fork_user}/{repo_name}.git';\
	        subprocess.run(['git', '-C', dest, 'remote', 'add', fork, fork_url]);\
	print('Done.')\
	"
