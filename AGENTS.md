# Agent guide

This repository is public. Everything committed here, and every PR title,
body and comment, is visible to anyone.

## Before any commit, PR or push

1. Review the change locally first. Nothing is pushed for review.
2. Run a privacy review of the full diff, the commit messages and the PR text.
   It must find none of:
   - email addresses, personal names or handles that aren't already public on
     this repo;
   - absolute local paths (`/home/...`, `~/...`), hostnames, IPs, ports or
     machine details;
   - API keys, tokens or other credentials;
   - names of or links to private repositories, internal docs, issue numbers
     or agent/thread ids;
   - text we may not redistribute (e.g. the CC BY-NC William Davidson English
     translation). Store refs and our own annotations instead.
   `python3 tools/privacy_check.py` is the automated part. Names that must not
   appear go in `.privacy_patterns` (gitignored, one regex per line), not in
   the script.
3. Check that commit author and committer use a GitHub noreply address.
4. Never commit, push or open a PR unless the maintainer explicitly asks.

No AI attribution in commit messages or PR descriptions.
