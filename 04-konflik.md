# 04 — Konflik Merge

Konflik muncul saat dua branch mengubah **baris yang sama** (atau satu edit, satu hapus file).

## Praktik: buat konflik sengaja (repo baru)
```bash
mkdir d:\git-konflik ; cd d:\git-konflik
git init
echo "Judul: Belajar Git" > app.txt
git add . ; git commit -m "awal"

git switch -c cabang-a
echo "Judul: Git itu Mudah" > app.txt
git commit -am "ubah judul versi A"

git switch main
git switch -c cabang-b
echo "Judul: Git itu Seru" > app.txt
git commit -am "ubah judul versi B"

git switch main
git merge cabang-a          # fast-forward, aman
git merge cabang-b          # KONFLIK
```
Output:
```
CONFLICT (content): Merge conflict in app.txt
Automatic merge failed; fix conflicts and then commit the result.
```

## Membaca penanda konflik
Buka `app.txt`:
```
<<<<<<< HEAD
Judul: Git itu Mudah
=======
Judul: Git itu Seru
>>>>>>> cabang-b
```
- Atas (`HEAD`) = versi branch kamu sekarang (main).
- Bawah = versi branch yang di-merge.

## Menyelesaikan
1. Edit file: pilih salah satu / gabungkan, **hapus** baris `<<<<<<<`, `=======`, `>>>>>>>`.
   Misal hasil: `Judul: Git itu Mudah dan Seru`
2. Tandai selesai & commit:
   ```bash
   git add app.txt
   git commit            # pesan merge otomatis, simpan & tutup editor
   git lg
   ```

## Perintah bantu
| Perintah | Fungsi |
|---|---|
| `git status` | daftar file "both modified" |
| `git diff` | lihat konflik |
| `git merge --abort` | batalkan, kembali ke sebelum merge |
| `git checkout --ours file` | ambil versi kita (main) |
| `git checkout --theirs file` | ambil versi mereka |
| `git mergetool` | alat visual (VS Code: klik Accept Current/Incoming/Both) |

Coba juga: ulangi dari awal tetapi pakai `git merge --abort` di tengah.

## Tips mencegah konflik
- Merge/pull `main` ke branch fitur secara rutin.
- Branch pendek umurnya, perubahan kecil.
- Hindari memformat ulang file besar bersamaan.

## Latihan mandiri
Buat konflik pada **2 file** sekaligus; selesaikan satu pakai `--ours`, satunya gabung manual.
