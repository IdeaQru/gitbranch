# 00 — Fundamental

## Ide besar
- **Commit** = snapshot seluruh proyek + pesan + penunjuk ke commit induk (parent).
- **Branch** = hanya *penunjuk (pointer) bernama* ke satu commit. Murah, cepat, bukan salinan folder.
- **HEAD** = penunjuk "kamu sedang di mana" (biasanya menunjuk ke sebuah branch).
- Commit baru: branch yang sedang aktif (lewat HEAD) maju ke commit baru itu.

```
A---B---C   <- main
         \
          D---E  <- fitur   (HEAD -> fitur)
```
`main` menunjuk C, `fitur` menunjuk E. Dua jalur kerja terpisah, tanpa saling ganggu.

## Tiga area
```
Working directory --git add--> Staging (index) --git commit--> Repository
   (file yang kamu edit)        (antrean commit)               (riwayat)
```
- `git status` memberi tahu file ada di area mana.
- `git diff` = working vs staging; `git diff --staged` = staging vs commit terakhir.

## Mengapa branching?
- Kerjakan fitur/bugfix terisolasi; `main` tetap stabil.
- Eksperimen berani; gagal? hapus branch saja.
- Kerja tim paralel; digabung nanti lewat merge/rebase/PR.

## Istilah
| Istilah | Arti |
|---|---|
| main/master | branch utama (default) |
| merge | gabung riwayat dua branch |
| rebase | pindahkan/ulang commit di atas basis lain |
| conflict | dua perubahan di tempat sama, Git minta kamu memilih |
| remote / origin | repo di server (GitHub dll.), `origin` = nama default |
| upstream/tracking | branch lokal yang terhubung ke branch remote |
| detached HEAD | HEAD menunjuk commit langsung, bukan branch |

## Cek paham
1. Apa yang berubah di disk saat membuat branch baru? (Jawab: hampir tidak ada, hanya 1 pointer.)
2. Jika di `fitur` kamu commit, branch mana yang maju?
