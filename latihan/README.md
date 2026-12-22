# Latihan

Kerjakan di folder baru di luar `d:\branching-git` (mis. `d:\lab\labN`). Setelah tiap langkah jalankan `git log --oneline --graph --all`. Bandingkan dengan "Hasil yang diharapkan". Jangan lihat kunci dulu.

| Lab | Topik | Modul |
|---|---|---|
| 1 | Commit & branch pertama | 01-02 |
| 2 | Banyak branch & hapus | 02 |
| 3 | Fast-forward vs three-way | 03 |
| 4 | Selesaikan konflik | 04 |
| 5 | Rebase & squash | 05 |
| 6 | Remote lokal | 06 |
| 7 | Stash & cherry-pick | 08 |
| 8 | Reset, revert, reflog | 08 |
| Capstone | Simulasi tim | 07 |

Kunci jawaban ada di bagian bawah tiap lab.

---

## Lab 1 — Commit & branch pertama
**Tugas**
1. `git init`, buat `hello.txt` (isi "v1"), commit "v1".
2. Ubah jadi "v2", commit. Ubah jadi "v3", commit.
3. Buat branch `dev`, pindah ke sana, tambah `dev.txt`, commit.
4. Kembali ke `main`: pastikan `dev.txt` tidak ada.

**Diharapkan**: graph menampilkan `dev` satu commit di depan `main`.

<details><summary>Kunci</summary>

```bash
git init
echo v1 > hello.txt ; git add . ; git commit -m "v1"
echo v2 > hello.txt ; git commit -am "v2"
echo v3 > hello.txt ; git commit -am "v3"
git switch -c dev
echo dev > dev.txt ; git add . ; git commit -m "dev"
git switch main ; dir
```
</details>

## Lab 2 — Banyak branch
**Tugas**: dari `main` buat `a`, `b`, `c`, masing-masing 1 commit dengan file berbeda. Hapus `b` dengan `-d` (apa yang terjadi?), lalu `-D`. Ganti nama `c` jadi `feature/c`.

**Diharapkan**: `-d` gagal "not fully merged"; `-D` berhasil.

<details><summary>Kunci</summary>

```bash
git switch -c a ; echo a>a.txt ; git add . ; git commit -m a
git switch main ; git switch -c b ; echo b>b.txt ; git add . ; git commit -m b
git switch main ; git switch -c c ; echo c>c.txt ; git add . ; git commit -m c
git switch main
git branch -d b     # error
git branch -D b
git branch -m c feature/c
```
</details>

## Lab 3 — Fast-forward vs three-way
**Tugas**: Mulai dengan 1 commit di main. Buat `x` (1 commit) dan `y` (1 commit), keduanya dari main. Merge `x` ke main, lalu merge `y`. Mana yang FF, mana yang merge commit? Ulangi `y` dengan `--no-ff` dari awal.

**Diharapkan**: `x` fast-forward, `y` three-way (karena main sudah maju).

<details><summary>Kunci</summary>

```bash
git init ; echo 0>f.txt ; git add . ; git commit -m base
git switch -c x ; echo x>x.txt ; git add . ; git commit -m x
git switch main ; git switch -c y ; echo y>y.txt ; git add . ; git commit -m y
git switch main
git merge x
git merge y -m "merge y"
git log --oneline --graph
```
</details>

## Lab 4 — Konflik
**Tugas**: file `menu.txt` berisi `Kopi`. Branch `p` ubah jadi `Kopi Susu`, branch `q` ubah jadi `Kopi Hitam`. Merge keduanya ke main, selesaikan agar hasil `Kopi Susu Hitam`. Lalu ulangi, kali ini batalkan dengan `--abort`.

**Diharapkan**: merge `p` FF; merge `q` konflik; setelah selesai ada merge commit.

<details><summary>Kunci</summary>

```bash
git init ; echo Kopi>menu.txt ; git add . ; git commit -m awal
git switch -c p ; echo "Kopi Susu">menu.txt ; git commit -am p
git switch main ; git switch -c q ; echo "Kopi Hitam">menu.txt ; git commit -am q
git switch main ; git merge p ; git merge q
# edit menu.txt -> "Kopi Susu Hitam", hapus penanda
git add menu.txt ; git commit
```
</details>

## Lab 5 — Rebase & squash
**Tugas**: main punya 2 commit; `fitur` punya 4 commit "wip". `main` maju 1 commit lagi. Rebase `fitur` ke main, lalu `rebase -i` squash 4 commit jadi 1, lalu merge FF ke main.

**Diharapkan**: riwayat akhir lurus, hanya 1 commit fitur.

<details><summary>Kunci</summary>

```bash
git switch fitur
git rebase main
git rebase -i HEAD~4     # pick pertama, squash/fixup sisanya
git switch main ; git merge fitur
```
</details>

## Lab 6 — Remote lokal
**Tugas**: `git init --bare d:\lab\server.git`. Dua clone: `alice`, `bob`. Alice push `main`. Bob clone, buat `bob/fitur`, push. Alice `fetch` lalu lihat branch bob, merge ke main, push. Bob `pull`.

**Diharapkan**: `git branch -a` pada Alice menampilkan `remotes/origin/bob/fitur`.

<details><summary>Kunci</summary>

```bash
git init --bare server.git
git clone server.git alice ; cd alice ; echo a>a.txt ; git add . ; git commit -m a ; git push -u origin main
cd .. ; git clone server.git bob ; cd bob ; git switch -c bob/fitur ; echo b>b.txt ; git add . ; git commit -m b ; git push -u origin bob/fitur
cd ../alice ; git fetch ; git merge origin/bob/fitur ; git push
cd ../bob ; git switch main ; git pull
```
</details>

## Lab 7 — Stash & cherry-pick
**Tugas**: (a) Edit file tanpa commit, stash, pindah branch, kembali, pop. (b) Di branch `fitur` buat 3 commit; ambil hanya commit ke-2 ke `main` dengan cherry-pick.

**Diharapkan**: main hanya punya perubahan commit ke-2.

<details><summary>Kunci</summary>

```bash
git stash push -m wip ; git switch main ; git switch - ; git stash pop
git log fitur --oneline          # catat hash commit ke-2
git switch main ; git cherry-pick <hash>
```
</details>

## Lab 8 — Reset, revert, reflog
**Tugas**: Buat 4 commit c1..c4. (a) `reset --soft HEAD~1`, lihat status, commit ulang. (b) `reset --hard HEAD~2` lalu pulihkan dengan reflog. (c) `revert` satu commit tengah. 

**Diharapkan**: setelah (b) reflog mengembalikan c4; (c) menambah commit "Revert ...".

<details><summary>Kunci</summary>

```bash
git reset --soft HEAD~1 ; git status ; git commit -m c4
git reset --hard HEAD~2 ; git reflog ; git reset --hard HEAD@{1}
git revert <hash-c2>
```
</details>
