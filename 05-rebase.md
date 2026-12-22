# 05 — Rebase

Rebase = "putar ulang" commit branch kamu di atas ujung branch lain → riwayat **lurus**.

```
Sebelum:   A---B---E  (main)        Sesudah rebase fitur ke main:
                \                    A---B---E---C'---D'  (fitur)
                 C---D (fitur)
```
C' dan D' adalah commit **baru** (hash berbeda) dengan isi perubahan sama.

## Perintah
```bash
git switch fitur
git rebase main              # taruh commit fitur di atas main terbaru
git switch main
git merge fitur              # sekarang fast-forward, riwayat lurus
```
Jika konflik: selesaikan file → `git add file` → `git rebase --continue`.
Batal: `git rebase --abort`. Lewati commit: `git rebase --skip`.

## Praktik A: rebase biasa (repo baru)
```bash
mkdir d:\git-rebase ; cd d:\git-rebase
git init
echo awal > app.txt ; git add . ; git commit -m "A awal"
git switch -c fitur
echo f1 > f1.txt ; git add . ; git commit -m "C fitur 1"
echo f2 > f2.txt ; git add . ; git commit -m "D fitur 2"
git switch main
echo m1 > m1.txt ; git add . ; git commit -m "E main"
git lg                          # bentuk bercabang

git switch fitur
git rebase main
git lg                          # kini lurus
git switch main
git merge fitur                 # fast-forward
```

## Praktik B: interactive rebase (rapikan commit)
```bash
git switch -c rapikan
echo 1 > r.txt ; git add . ; git commit -m "wip"
echo 2 >> r.txt ; git commit -am "wip lagi"
echo 3 >> r.txt ; git commit -am "perbaiki typo"
git rebase -i HEAD~3
```
Editor terbuka:
```
pick  aaa wip
pick  bbb wip lagi
pick  ccc perbaiki typo
```
Ubah jadi:
```
reword aaa wip              # ubah pesan
squash bbb wip lagi         # gabung ke atasnya
fixup  ccc perbaiki typo    # gabung, buang pesan
```
Simpan → edit pesan akhir → `git lg` : 3 commit jadi 1.
Opsi: `pick, reword, edit, squash, fixup, drop`; urutan baris = urutan commit.

## Merge vs Rebase
| | Merge | Rebase |
|---|---|---|
| Riwayat | bercabang, jujur | lurus, bersih |
| Commit asli | tetap | diganti hash baru |
| Aman di branch bersama | ya | **tidak** |

## ATURAN EMAS
**Jangan rebase commit yang sudah di-push & dipakai orang lain.** Rebase hanya untuk branch lokal/pribadi. Jika terpaksa setelah push branch pribadi: `git push --force-with-lease` (bukan `--force`).

## Latihan mandiri
Buat 5 commit "wip", squash jadi 2 commit bermakna dengan `rebase -i`.
