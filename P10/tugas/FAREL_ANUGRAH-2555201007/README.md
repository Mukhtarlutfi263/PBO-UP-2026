# pbo-sipala-CONTOH — Pertemuan 10

Kode acuan Pertemuan 10 — Pemrograman Berorientasi Objek
Prodi Teknik Informatika, Fakultas Teknik, Universitas Pahlawan Tuanku Tambusai

## Hierarki SipalaError

```
SipalaError                                (Exception)
│
├─ DataTidakValid                          (juga ValueError)
│  ├─ TarifTidakValid          tarif di luar rentang wajar
│  ├─ NikTidakValid            NIK bukan 16 digit angka
│  ├─ HariTidakValid           jumlah hari tidak masuk akal
│  ├─ TeleponTidakValid        nomor telepon tidak sah
│  └─ BarisPendataanRusak      baris CSV tidak dapat dibaca
│
└─ AturanUsahaDilanggar                    (BUKAN ValueError)
   ├─ AlatSudahAdaDalamSewa    alat sama dua kali dalam satu transaksi
   ├─ BatasAlatTerlampaui      melebihi sepuluh alat per transaksi
   └─ TransaksiTerkunci        transaksi selesai atau batal diubah
```

| | `DataTidakValid` | `AturanUsahaDilanggar` |
|---|---|---|
| Sebab | Bentuk masukannya salah | Bentuknya benar, aturannya melarang |
| Jawaban ke pengurus | "Silakan ketik ulang" | "Tidak diizinkan, sebabnya …" |
| Juga `ValueError`? | Ya, disengaja | Tidak, dan itu memang benar |

Pewarisan ganda `DataTidakValid(SipalaError, ValueError)` disengaja: kita
mempersempit makna penolakan tanpa mematahkan kode lama yang menangkap
`ValueError`. Cabang aturan usaha sengaja **tidak** diberi perlakuan sama —
karena menangkap pelanggaran aturan sebagai `ValueError` memang keliru sejak awal.

## Tiga gerbang

```
python periksa_pbo.py src --profil p10
python -m mypy
python -m pytest
python -m src.main
```

Keluaran yang diharapkan:

```
LOLOS. Tidak ada pelanggaran disiplin berorientasi objek.
Success: no issues found in 36 source files
201 passed
```

## Rantai penyebab

```
baca_rupiah("150.000")                  →  150000
baca_rupiah("Rp1.250.000")              →  1250000
baca_rupiah("seratus lima puluh ribu")  →  ditolak: tarif tidak dapat dibaca
                                            sebabnya: ValueError  (di __cause__)
```

## Context manager: transaksi tidak setengah jadi

```
Jumlah alat sebelum: 0
  tambah traktor  ✓
  tambah pompa    ✓
  tambah kembar   ✗ ditolak
Jumlah alat sesudah: 0 — kembali ke keadaan semula
```

Perhatikan kata `raise` sendirian di baris terakhir context manager. Tanpanya,
eksepsi akan tertelan dan pemanggil tidak mengetahui bahwa transaksi gagal.

## Dua hal yang perlu dihindari

**1. Menelan eksepsi**

Jangan menggunakan `except` kosong atau `pass` untuk mengabaikan kegagalan.
Tangani kesalahan secara tepat atau lempar ulang dengan `raise` agar pemanggil
mengetahui bahwa operasi tidak berhasil.

**2. Urutan cabang `except` terbalik**

Letakkan penanganan eksepsi yang lebih khusus sebelum eksepsi yang lebih umum.
Jika cabang umum diletakkan lebih dahulu, cabang khusus tidak akan pernah
tercapai.
## Catatan versi

`pyproject.toml` memakai `python_version = "3.14"`. Sesuaikan pada berkas milik
dosen bila laboratorium memakai versi lain — bukan pada berkas milik mahasiswa.
