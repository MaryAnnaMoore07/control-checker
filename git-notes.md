- Git status: shows what changed, stages or untracked on your computer and whether my branch is ahead or beind GitHub.
- Git add: adding the modifications of the file to the local repo
- Git commit: Saves a snapshot to your local repo.
- Git push: pushing the saved modifications/changes up to my GitHub repo.
- Git switch: switches between the branches that you have created. It allows you to be able to modify the practice branch with the main branch once its ready for production.
- Git merge: combines one branch's changes into another, such as a finished branch into main. On GitHub I do this through a PR. 
- Git restore <file>: disregards my unsaved/uncommitted changes in that file and puts it back to its last committed version. This can't be undone.  
- Git reset --soft HEAD~1: this one keeps the changes that are made but undoes the commit as a whole. For commits that haven't been pushed yet but that have been created.  
- Git revert HEAD: makes a new commit that reverses an old one, without rewriting history. Safe for commits already pushed to GitHub.
- Git pull: This downloads new work from GitHub and updates your local branch.
- Git fetch --prune: Deletes the branch information within the local copy stored on the computer after it was already removed from GitHub.

## Start of every session
- git switch main, then git pull gets the newest main from GitHub, so any new branch I make starts from up-to-date code. 

## First push of a new branch
- git push -u origin <branch>. The -u links my local branch to its GitHub branch, so later git push and git pull work without naming it. 

## CI (GitHub Actions)
- The file lives in the repo at .github/workflows/check.yml and runs on GitHub's computers when a PR is opened or updated and when something is pushed to main, not on every push to every branch.
- A red check means a step in the job exited with a non-zero exit code (hint: think exit codes)
- I test the tool with two files: tests/all_pass.csv (should exit 0) and tests/has_failure.csv (should exit 1).

## Branch protection
- It stops me from merging unless the PR came through the check and the check job passed. It also blocks direct pushes to main.
- Why it matters: A failing check can't be merged by accident, so main always has code that passed its tests. It also leaves a record for audits. 