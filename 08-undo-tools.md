# 08 — Alat Penyelamat

## stash — simpan pekerjaan setengah jadi
```bash
git stash push -m "wip login"   # simpan perubahan tracked
git stash push -u               # termasuk file untracked
git stash list
git stash pop                   # kembalikan + hapus dari daftar
git stash apply stash@{1}       # kembalikan, tetap tersimpan
git stash drop stash@{0}
```
Praktik: edit `app.txt` tanpa commit → `git switch main` kadang ditolak → `git stash` → pindah → kerja → balik → `git stash pop`.

## cherry-pick — ambil 1 commit dari branch lain
```bash
git switch main
git cherry-pick <hash>
git cherry-pick A^..B           # rentang
```
Berguna: commit nyasar di branch salah, atau bawa bugfix ke branch rilis.

## restore — batalkan perubahan file
```bash
git restore file.txt            # buang perubahan working
git restore --staged file.txt   # keluarkan dari staging
```

## reset — pindahkan pointer branch (mengubah riwayat lokal)
| Mode | Pointer | Staging | Working |
|---|---|---|---|
| `--soft` | pindah | tetap | tetap |
| `--mixed` (default) | pindah | reset | tetap |
| `--hard` | pindah | reset | **reset (hilang!)** |
```bash
git reset --soft HEAD~1         # batalkan commit, perubahan tetap staged
git reset --hard HEAD~1         # buang commit & perubahan
```
Praktik: buat 3 commit, coba ketiga mode, lihat `git status` & `git lg` tiap kali.

## revert — batalkan dengan commit baru (aman untuk branch bersama)
```bash
git revert <hash>
git revert -m 1 <hash-merge>    # revert merge commit
```
Aturan: **sudah di-push → revert. Masih lokal → reset boleh.**

## reflog — jaring pengaman
Mencatat setiap posisi HEAD (±90 hari). Salah `reset --hard` atau salah hapus branch? 
```bash
git reflog
git reset --hard HEAD@{2}       # kembali ke posisi itu
git switch -c pulih <hash>      # atau bangkitkan branch yang terhapus
```
Praktik penyelamatan:
```bash
git switch -c rahasia
echo x > x.txt ; git add . ; git commit -m "penting"
git switch main
git branch -D rahasia           # "oops"
git reflog                      # cari hash "penting"
git switch -c rahasia <hash>    # pulih
```
## Ringkas keputusan
- Salah di working dir → `restore`
- Salah commit lokal → `reset` / `commit --amend`
- Salah commit yang sudah push → `revert`
- Hilang sesuatu → `reflog`
- Pekerjaan terpotong → `stash`
- Perlu 1 commit saja → `cherry-pick`
