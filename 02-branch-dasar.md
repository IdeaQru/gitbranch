# 02 — Branch Dasar

## Perintah
| Tujuan | Perintah |
|---|---|
| Lihat branch lokal | `git branch` |
| Lihat + commit terakhir | `git branch -v` |
| Lihat semua (termasuk remote) | `git branch -a` |
| Buat branch (tidak pindah) | `git branch fitur-login` |
| Pindah branch | `git switch fitur-login` (modern) / `git checkout fitur-login` |
| Buat + pindah | `git switch -c fitur-login` / `git checkout -b fitur-login` |
| Buat dari commit tertentu | `git switch -c hotfix a1b2c3d` |
| Ganti nama | `git branch -m nama-lama nama-baru` |
| Hapus (sudah merged) | `git branch -d fitur-login` |
| Hapus paksa | `git branch -D fitur-login` |
| Pindah ke branch sebelumnya | `git switch -` |

## Praktik (lanjut dari repo `d:\git-lab` di modul 01)
```bash
git branch                       # * main
git switch -c fitur-login        # buat + pindah
git branch                       # * fitur-login, main
```
Buat commit di branch fitur:
```bash
echo "fitur login" > login.txt
git add login.txt
git commit -m "Tambah login.txt"
git lg        # alias dari README; atau git log --oneline --graph --all
```
Harapan:
```
* e5f6g7h (HEAD -> fitur-login) Tambah login.txt
* c3d4e5f (main) Tambah baris 3
...
```
Sekarang pindah ke main dan lihat bahwa `login.txt` **hilang** dari folder:
```bash
git switch main
dir            # login.txt tidak ada
git switch fitur-login
dir            # login.txt kembali
```
Itulah isolasi branch.

Branch kedua dari main:
```bash
git switch main
git switch -c fitur-profil
echo "profil" > profil.txt
git add . ; git commit -m "Tambah profil.txt"
git lg
```
Sekarang ada 3 branch bercabang dari `main`.

## Hapus branch
```bash
git branch -d fitur-profil      # GAGAL jika belum di-merge (aman)
git branch -D fitur-profil      # paksa (commit bisa hilang dari pandangan)
```

## Latihan mandiri
1. Buat `eksperimen`, commit 2 kali, lalu hapus dengan `-D`. Cek `git lg`.
2. Buat branch dari commit lama: `git switch -c lama <hash>`.
3. Ganti nama `fitur-login` jadi `feature/login`.

## Kesalahan umum
- Pindah branch dengan perubahan belum di-commit → Git menolak jika bentrok. Solusi: commit atau `git stash` (modul 08).
- Commit di branch yang salah → lihat modul 08 (cherry-pick/reset).
