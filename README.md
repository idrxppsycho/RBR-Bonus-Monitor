# RBR Bonus Monitor — free GitHub Actions version

## What this version does
- GitHub Actions runs a scheduled task every 5 minutes.
- `monitor.py` records a timestamp and a clear status message.
- The static dashboard reads `status.json`.
- No always-on web server is required.

## Important: it does not claim bonuses
No developer-authorized Rocket Bot Royale bonus-claim interface has been verified. This project deliberately does not automate game login, imitate browser requests, or store account credentials. It is a cloud scheduler and status dashboard only until an authorized integration exists.

## Set up
1. Create a **public** GitHub repository named `rbr-bonus-monitor-free`. Public repositories receive free standard GitHub-hosted Actions usage. If you prefer a private repository, check the current Actions minutes allowance first; a five-minute schedule may exceed the included monthly minutes.
2. Upload all files from this folder, including the hidden `.github` folder.
3. In the repository, open **Actions** and enable workflows if GitHub asks.
4. Open **Settings → Pages**. Under Build and deployment, choose **Deploy from a branch**, select `main` and `/ (root)`, then Save.
5. Open **Actions → RBR bonus monitor → Run workflow** once to initialize `status.json`.
6. After Pages publishes, your dashboard address will be `https://YOUR-USERNAME.github.io/rbr-bonus-monitor-free/`.

## Scheduling notes
The workflow uses `*/5 * * * *` (every five minutes). GitHub says scheduled workflows can be delayed during high load and are not guaranteed to start at the exact minute. The repository must have activity within the preceding 60 days or scheduled workflows can be disabled. A public repository is visible to everyone; this project contains no credentials.

## Files
- `.github/workflows/check.yml` — scheduled workflow
- `monitor.py` — writes status and recent log
- `status.json` — latest status/history
- `index.html` — dashboard
