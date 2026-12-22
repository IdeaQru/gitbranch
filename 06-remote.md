# 06 — Remote (GitHub)

## Konsep
- `origin` = alias URL repo remote.
- `origin/main` = salinan lokal posisi main di remote (remote-tracking branch), diperbarui saat fetch.
- **fetch** = unduh saja. **pull** = fetch + merge (atau rebase).

## Perintah
| Tujuan | Perintah |
|---|---|
| Hubungkan remote | `git remote add origin <url>` |
| Lihat remote | `git remote -v` |
| Clone | `git clone <url>` |
| Push pertama + tracking | `git push -u origin main` |
| Push berikutnya | `git push` |
| Unduh tanpa gabung | `git fetch` / `git fetch --prune` |
| Unduh + gabung | `git pull` |
| Unduh + rebase | `git pull --rebase` |
| Push branch baru | `git push -u origin fitur-x` |
| Ambil branch remote | `git switch fitur-x` (otomatis tracking) |
| Hapus branch remote | `git push origin --delete fitur-x` |
| Lihat tracking | `git branch -vv` |

## Praktik tanpa akun (remote "bare" lokal)
```bash
mkdir d:\git-remote ; cd d:\git-remote
git init --bare server.git

cd d:\git-lab
git remote add origin d:/git-remote/server.git
git push -u origin main
git branch -vv
```
Simulasi rekan kerja:
```bash
cd d:\
git clone d:/git-remote/server.git rekan
cd rekan
git switch -c fitur-rekan
echo "dari rekan" > rekan.txt ; git add . ; git commit -m "kerja rekan"
git push -u origin fitur-rekan
```
Kembali ke repo kamu:
```bash
cd d:\git-lab
git fetch
git branch -a                    # terlihat remotes/origin/fitur-rekan
git lg
git switch fitur-rekan           # buat branch lokal tracking
git merge main                   # atau lanjut kerja
```
Rekan push perubahan ke main, kamu ambil:
```bash
git switch main
git pull            # atau: git pull --rebase
```
Hapus branch remote:
```bash
git push origin --delete fitur-rekan
git fetch --prune
```
Dengan GitHub: buat repo kosong, ganti URL dengan `https://github.com/user/repo.git`.

## Push ditolak (non-fast-forward)
Remote punya commit yang kamu belum punya. Solusi: `git pull --rebase` (atau `git pull`), selesaikan konflik, lalu `git push`.

## Latihan mandiri
Buat konflik antar dua clone (ubah baris sama, push dari satu, pull dari yang lain), lalu selesaikan.
