# 03 — Merge

Aturan: **pindah ke branch penerima, lalu merge branch sumber.**
```bash
git switch main
git merge fitur-login
```

## Jenis merge
### 1. Fast-forward
Terjadi jika `main` tidak punya commit baru sejak cabang dibuat. Pointer main cuma maju.
```
Sebelum:  A---B  (main)         Sesudah:  A---B---C---D (main, fitur)
               \
                C---D (fitur)
```
### 2. Three-way (merge commit)
Terjadi jika kedua branch sama-sama bergerak. Git membuat commit gabungan dengan 2 parent.
```
A---B---E          (main)            A---B---E---M  (main)
     \                                    \     /
      C---D (fitur)                        C---D
```
## Opsi
| Opsi | Efek |
|---|---|
| `--ff-only` | gagal jika bukan fast-forward |
| `--no-ff` | selalu buat merge commit (riwayat fitur tetap terlihat) |
| `--squash` | gabung semua commit fitur jadi 1 perubahan staged; kamu commit sendiri |
| `--abort` | batalkan merge yang sedang berjalan |

## Praktik A: fast-forward
```bash
cd d:\git-lab
git switch main
git merge fitur-login
```
Harapan: `Fast-forward`, `login.txt` muncul di main.
```bash
git lg
```

## Praktik B: three-way
`fitur-profil` bercabang dari main lama, sementara main sudah maju (karena merge A) → merge menghasilkan merge commit:
```bash
git switch main
git merge fitur-profil -m "Merge fitur-profil"
git lg
```
Harapan: ada bentuk "diamond" di graph.

## Praktik C: --no-ff
```bash
git switch -c fitur-footer
echo "footer" > footer.txt
git add . ; git commit -m "Tambah footer"
git switch main
git merge --no-ff fitur-footer -m "Merge fitur-footer"
git lg
```
Walau bisa fast-forward, merge commit tetap dibuat.

## Praktik D: --squash
```bash
git switch -c fitur-ui
echo a > a.txt ; git add . ; git commit -m "ui 1"
echo b > b.txt ; git add . ; git commit -m "ui 2"
git switch main
git merge --squash fitur-ui
git commit -m "Tambah UI (squash)"
git lg
```
Hasil: main hanya mendapat **1** commit; `fitur-ui` tidak dianggap merged → hapus dengan `-D`.

## Bersihkan
```bash
git branch -d fitur-login fitur-profil fitur-footer
git branch -D fitur-ui
```

## Latihan mandiri
Buat 2 branch yang mengubah **file berbeda**, merge keduanya ke main. Tentukan mana yang fast-forward dan mana three-way.
