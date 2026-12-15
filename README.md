# Personal website PR preview

This repository hosts the public, noindex review copy of [website draft PR #1](https://github.com/alaza/alaza.github.io/pull/1). The production repository's `main` branch and Pages configuration are not used for publishing this preview.

- Preview: https://alexandroslazaridis.com/site-preview/
- Edit the draft on `alaza/alaza.github.io` branch `draft/homepage-ideas-role-copy`; do not edit generated Pages content here.
- The workflow checks the exact PR head every five minutes and publishes it when the PR is open. GitHub may delay scheduled runs. To refresh sooner, run **Actions → Update website draft preview → Run workflow** in this repository.
- The published revision is shown at `/site-preview/preview-commit.txt`.
- When PR #1 is closed, the next workflow run replaces the preview with a retirement page.
- The link is public, not password-protected; `noindex` asks search engines not to list it. Do not put private material in the preview.
- GitHub can disable scheduled workflows after 60 days of inactivity in this repository; re-enable the workflow in Actions if needed.
