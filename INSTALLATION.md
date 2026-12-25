# Installation

This folder replaces the contents of `shahzeenf602-ui/shahzeenf602-ui`.

## Upload with Git (recommended)

Unzip, then from the folder that contains `shahzeen-profile`:

```bash
git clone https://github.com/shahzeenf602-ui/shahzeenf602-ui
cp -r shahzeen-profile/. shahzeenf602-ui/
cd shahzeenf602-ui
git rm --ignore-unmatch assets/profile-banner.png   # old red/black banner, no longer used
git add -A
git commit -m "Espresso and lavender redesign"
git push
```

If the push is rejected because the daily bot committed first, run
`git pull --rebase -X theirs` and then `git push`.

## Upload in the browser

1. **Add file → Upload files**, drag in the contents of `shahzeen-profile`, commit.
2. Check that `.github/workflows/snake.yml` changed. Hidden folders are often skipped;
   if so, open that file on GitHub and paste in the new contents. Without this,
   the next run brings back the old snake colors.
3. Delete `assets/profile-banner.png`.

## After uploading

The push starts **Update profile dashboard** automatically. If it does not, run it from the
**Actions** tab. It refreshes the statistics, languages, milestones, activity and both snakes.
Then hard-refresh your profile (Ctrl+Shift+R). Image caching can delay changes by a few minutes.

The old `output` branch is no longer used and can be deleted.

## Editing

- Name, role, About, tech stack, projects, buttons, footer: edit `scripts/build_assets.py`,
  then run `python3 scripts/build_assets.py`.
- Data card design: `scripts/cards.py` (redrawn by the workflow).
- Palette: Espresso `#3B2928`, Lavender `#C8B6E2`, Soft Cream `#F5F0E8`.
