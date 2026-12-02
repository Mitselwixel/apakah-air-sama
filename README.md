# Apakah semua air sama?

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![prize $2](https://img.shields.io/badge/prize-%242-brightgreen)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![entry free](https://img.shields.io/badge/entry-free-lightgrey)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Entry for the make.fun bounty
[Apakah semua air sama?](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
($2, winner-takes-all, free entry).

Owner: [Mitselwixel](https://github.com/Mitselwixel) · Repo: `apakah-air-sama`

## The line

```
Tidak — yang satu turun dari langit, yang satu mahal cuma karena botolnya, dan yang satu asin karena diam-diam menyimpan semua rahasiamu.
```

Satu kalimat, satu baris, Bahasa Indonesia — jawaban "tidak" dengan alasan:
air hujan turun dari langit, air mineral mahal cuma karena botolnya, dan air
mata asin karena diam-diam menyimpan rahasia.

## How it works

`main.py` (Python 3, standard library only, deterministic) writes the line
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), after
self-checking the gate: 1–140 characters, single line, not only whitespace,
no trailing whitespace. It then reads the file back and verifies the bytes
match exactly, exiting non-zero on any failure.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/airsama-out python3 main.py
cat /tmp/airsama-out/entry.txt
```
