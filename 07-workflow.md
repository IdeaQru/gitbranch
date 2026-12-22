# 07 — Workflow Branching

## 1. GitHub Flow (paling sederhana, direkomendasikan)
```
main ──●────────●──────────●
        \      / \        /
         fitur-a   fitur-b
```
1. `main` selalu siap deploy.
2. Buat branch dari main: `git switch -c fitur/nama`.
3. Commit kecil & sering, push.
4. Buka Pull Request, review, merge ke main.
5. Hapus branch.

## 2. Git Flow (rilis terjadwal)
Branch tetap: `main` (produksi), `develop` (integrasi).
Branch sementara: `feature/*` (dari develop), `release/*` (dari develop), `hotfix/*` (dari main).
```
main     ──●───────────────●──────●(v1.1)
            \             /      /
develop      ●──●──●──●──●──●──●
                \    /
               feature/x
```
Alur release:
```bash
git switch -c release/1.0 develop
# perbaikan kecil...
git switch main    ; git merge --no-ff release/1.0 ; git tag v1.0
git switch develop ; git merge --no-ff release/1.0
```
Hotfix:
```bash
git switch -c hotfix/crash main
# perbaiki
git switch main    ; git merge --no-ff hotfix/crash ; git tag v1.0.1
git switch develop ; git merge --no-ff hotfix/crash
```
## 3. Trunk-based
Semua kerja di `main` / branch sangat pendek (< 1-2 hari), pakai feature flag. Cocok tim dengan CI kuat.

## Konvensi penamaan
`feature/login`, `bugfix/crash-saat-upload`, `hotfix/1.0.1`, `release/2.0`, `chore/update-deps`.

## Pesan commit yang baik
`<tipe>: <ringkas imperatif>` mis. `fix: perbaiki crash saat upload`. Tipe: feat, fix, docs, refactor, test, chore.

## Tag
```bash
git tag v1.0                 # ringan
git tag -a v1.0 -m "Rilis 1.0"
git push origin v1.0
```
## Perlindungan
Di GitHub: Settings → Branches → protect `main` (wajib PR, wajib review, wajib CI).

Praktik lengkap: lihat [latihan/capstone.md](latihan/capstone.md).
