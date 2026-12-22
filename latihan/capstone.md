# Capstone — Simulasi Proyek Tim

Tujuan: menjalankan GitHub Flow + hotfix + rilis dalam satu repo, memakai remote lokal.

## Setup
```bash
mkdir d:\lab\cap ; cd d:\lab\cap
git init --bare server.git
git clone server.git dev1
git clone server.git dev2
cd dev1
echo "# Toko" > README.md
echo "v0" > app.txt
git add . ; git commit -m "chore: inisialisasi"
git push -u origin main
```
`dev2`: `git pull`.

## Skenario (kerjakan berurutan)
1. **Fitur A (dev1)**: `feature/keranjang` — 2 commit pada `keranjang.txt`, push.
2. **Fitur B (dev2)**: `feature/pembayaran` — 2 commit pada `bayar.txt` + ubah `app.txt` jadi `v1-bayar`, push.
3. **dev1 merge fitur A ke main** dengan `--no-ff`, push main.
4. **dev2 sinkron**: `git fetch`, `git rebase origin/main` pada branch fitur-nya.
5. **Konflik sengaja**: dev1 sudah mengubah `app.txt` → `v1-keranjang`. Selesaikan konflik saat rebase (`app.txt` = `v1-keranjang+bayar`), `rebase --continue`, push `--force-with-lease`.
6. **dev2 squash** commit fitur B jadi 1 (`rebase -i`), merge ke main (FF), push.
7. **Rilis**: dev1 `git pull`, `git tag -a v1.0 -m "Rilis 1.0"`, `git push origin v1.0`.
8. **Hotfix**: bug di produksi. `git switch -c hotfix/1.0.1 v1.0`, ubah `app.txt`, commit, merge ke main `--no-ff`, tag `v1.0.1`, push.
9. **Salah langkah**: dev2 sengaja `reset --hard` hapus commit terakhir lokal, pulihkan dengan `reflog`.
10. **Bersih-bersih**: hapus branch fitur lokal & remote, `git fetch --prune`.

## Hasil akhir yang diharapkan
```
git log --oneline --graph --all --decorate
```
- `main` memuat merge fitur A (merge commit), fitur B (1 commit squash), hotfix (merge commit).
- Tag `v1.0` dan `v1.0.1` ada.
- Tidak ada branch fitur tersisa di `git branch -a`.

## Refleksi
- Kapan kamu memilih merge vs rebase tadi, dan mengapa?
- Mengapa `--force-with-lease`, bukan `--force`?
- Bagaimana hotfix masuk ke main tanpa membawa fitur setengah jadi?
