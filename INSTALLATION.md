# Installation

This folder goes into your profile repository, `shahzeenf602-ui/shahzeenf602-ui`.

## 1. Upload

With Git (run from inside the unzipped `project` folder's parent):

```bash
git clone https://github.com/shahzeenf602-ui/shahzeenf602-ui
cp -r project/. shahzeenf602-ui/
cd shahzeenf602-ui
git add -A
git commit -m "Redesign profile dashboard"
git push
```

`project/.` copies the hidden `.github` folder too. Your old `README.md` and
`.github/workflows/snake.yml` are replaced (both stay in Git history). Other files are untouched.

In the browser instead: **Add file → Upload files**, then check that
`.github/workflows/snake.yml` really arrived. Hidden folders are easy to miss;
if it did not, edit that file on GitHub and paste in the new contents.

## 2. Allow the workflow to commit

Repository **Settings → Actions → General → Workflow permissions → Read and write permissions → Save**.

## 3. Run it once

**Actions → Update profile dashboard → Run workflow**. A push that changes the workflow
also starts it. It then runs daily.

It rewrites `stats.svg`, `langs.svg`, `trophies.svg`, `activity.svg` and both snake files
with live data. No personal access token is needed.

## 4. Check

Open https://github.com/shahzeenf602-ui and hard-refresh (Ctrl+Shift+R).
GitHub caches images, so a change can take a few minutes to show.

## Before and after the first run

| Card | Shipped in this ZIP (25 Dec 2026) | After the workflow runs |
|---|---|---|
| Statistics | Counts from the five project repos and your contribution grid | Contributions, commits, pull requests, repositories, followers, stars |
| Languages | File sizes by extension in five project repos (an estimate, not GitHub's own method) | GitHub's language data for all public non-fork repos |
| Activity and snake | Your existing snake data, recoloured | Current contribution calendar |

## If something goes wrong

- **Push rejected (403):** repeat step 2.
- **Cards did not change:** open the failed run under Actions and read the red step. Old cards stay in place on failure.
- **Schedule stopped:** GitHub disables schedules in repositories with no activity for 60 days; re-enable it under Actions.
- The old `output` branch is no longer used. You can delete it.

## Editing

- Text and project cards: edit the SVG files directly; each is plain text.
- Palette: `#252B33`, `#C9E4F2`, `#FFD447`. Data-card colours are at the top of `scripts/cards.py`.
- "Liveness" milestone text is fixed in `scripts/update_cards.py`.
