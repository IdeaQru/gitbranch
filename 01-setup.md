# 01 — Setup & Repo Pertama

## Install & cek
```bash
git --version
```
Windows: https://git-scm.com/download/win (pilih default). Atau `winget install Git.Git`.

## Konfigurasi sekali saja
```bash
git config --global user.name  "Nama Kamu"
git config --global user.email "email@kamu.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"   # opsional: VS Code
git config --list --show-origin
```

## Praktik: repo pertama
```bash
mkdir d:\git-lab
cd d:\git-lab
git init
```
Hasil: `Initialized empty Git repository`. Folder tersembunyi `.git` dibuat.

```bash
echo "Halo Git" > app.txt
git status                 # app.txt = untracked
git add app.txt            # ke staging
git commit -m "Commit pertama: tambah app.txt"
git log --oneline
```
Hasil yang diharapkan:
```
a1b2c3d (HEAD -> main) Commit pertama: tambah app.txt
```

Tambah 2 commit lagi:
```bash
echo "baris 2" >> app.txt
git commit -am "Tambah baris 2"
echo "baris 3" >> app.txt
git commit -am "Tambah baris 3"
git log --oneline --graph --all
```
`-a` hanya meng-commit file yang sudah tracked.

## Kesalahan umum
- Lupa `git add` → commit kosong / file tak ikut.
- Pesan commit kosong → editor terbuka; gunakan `-m`.
- `git init` di folder salah (mis. di folder home) → hapus folder `.git`-nya.
