# SUBMIT-README — The Monday Morning Commit Message

- **Bounty:** The Monday Morning Commit Message
- **Slug:** `u-carbon-forge-the-monday-morning-commit-message-e1c0ff59`
- **Bounty URL:** https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59
- **Hadiah:** $2 (1st only). **Deadline:** 1 Des 2026 18:15 WITA (10:15 UTC).
- **Repo yang disarankan:** `makefun-monday-commit` (owner `yudhisutawan77`)
- **RULES (dari API kompetisi):** satu kalimat, gaya commit message git, menjelaskan kenapa production rusak Senin pagi; tanpa heading, tanpa screenshot; dinilai pairwise — kalimat yang menang perbandingan terbanyak menang. Tidak ada batas karakter eksplisit di RULES.

## Entry text (lengkap, 1 baris)

```
fix: Friday's deploy passed all weekend because prod had zero users on Saturdays and Sundays, so Monday's first login was its first real test
```

- **Jumlah karakter:** 141 (tanpa trailing newline; 142 byte dengan newline)
- **Jumlah baris:** 1

## Bukti uji grader-style

- Dijalankan dari cwd read-only (`/tmp/grader-ro`, `chmod a-w`), `ENTRY_OUT` unset, `MAKEFUN_OUTPUT_DIR=/tmp/grader-out`, `python3 -P -s main.py` → **exit 0**, entry.txt terisi entry di atas.
- Jalur resolver lain diuji: `ENTRY_OUT` sebagai file dan sebagai direktori → exit 0.
- md5 semua output identik: `69280d1b95aeb978d17300f30987b038` (grader-out, ENTRY_OUT file, ENTRY_OUT dir).

## File

- `main.py` — entry generator (resolver ENTRY_OUT → MAKEFUN_OUTPUT_DIR → /output/entry.txt → cwd/entry.txt)
- `README.md` — 3 badge live make.fun (URL pakai segmen slug) + link bounty
- `.makefun/owner.json` — 57 byte, tanpa trailing newline
- `SUBMIT-README.md` — file ini
