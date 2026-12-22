# Cheatsheet Git Branching

## Dasar
```
git init | git clone <url>
git status | git diff | git diff --staged
git add <f> | git add .
git commit -m "pesan" | git commit -am "pesan" | git commit --amend
git log --oneline --graph --all --decorate
```
## Branch
```
git branch                     daftar          git branch -a / -vv
git branch <n>                 buat            git switch -c <n>   buat+pindah
git switch <n>                 pindah          git switch -        kembali
git branch -m <lama> <baru>    ganti nama
git branch -d <n> / -D <n>     hapus / paksa
```
## Merge
```
git merge <n>   --no-ff   --ff-only   --squash   --abort
konflik: edit -> git add -> git commit
```
## Rebase
```
git rebase <basis>             git rebase -i HEAD~N
git rebase --continue | --abort | --skip
```
## Remote
```
git remote add origin <url> | git remote -v
git push -u origin <n> | git push
git fetch [--prune] | git pull [--rebase]
git push origin --delete <n>
git push --force-with-lease
```
## Perbaikan
```
git stash push -u -m "x" | list | pop | apply | drop
git cherry-pick <hash>
git restore <f> | git restore --staged <f>
git reset --soft|--mixed|--hard <ref>
git revert <hash>
git reflog
git tag -a v1.0 -m "msg" ; git push origin v1.0
```
## Referensi posisi
`HEAD`, `HEAD~1` (induk), `HEAD~3`, `main`, `origin/main`, `<hash>`, `HEAD@{n}` (reflog)
