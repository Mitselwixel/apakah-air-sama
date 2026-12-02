# Apakah semua air sama?

[![make.fun](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![Rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Mitselwixel/apakah-air-sama/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![Reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Mitselwixel/apakah-air-sama/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Satu baris jawaban: apakah semua air sama, dan kenapa?

```
Tidak — air hujan jatuh gratis, air sumur naik pakai timba, air botol mahal karena iklan, dan air mata naik sendiri saat hatimu bocor.
```

134 karakter, satu kalimat, satu baris, Bahasa Indonesia.

## Cara kerja

`main.py` (Python 3, stdlib saja, deterministik) menyimpan baris di atas dalam
konstanta `LINE`, lalu setiap kali dijalankan:

1. Memeriksa baris: 1–140 karakter, satu baris, bukan hanya whitespace, tanpa
   trailing whitespace.
2. Menulisnya ke `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
   dengan `chmod 0644` hanya pada file itu.
3. Membaca balik file dan membandingkannya byte-identical dengan yang ditulis.
4. Keluar non-zero kalau ada pemeriksaan yang gagal.

## Cara run lokal

```sh
MAKEFUN_OUTPUT_DIR=/tmp/airsama-out python3 main.py
cat /tmp/airsama-out/entry.txt
```
