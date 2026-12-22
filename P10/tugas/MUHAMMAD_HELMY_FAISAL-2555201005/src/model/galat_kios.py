"""Hierarki eksepsi untuk pengelolaan barang dagangan Kios Pertanian."""


class KiosError(Exception):
    """Induk seluruh kegagalan pada pengelolaan data dan transaksi kios."""


class DataKiosTidakValid(KiosError, ValueError):
    """Masukan tidak memenuhi bentuk atau rentang nilai yang sah."""


class KodeBarangTidakValid(DataKiosTidakValid):
    """Kode barang kosong atau tidak sesuai ketentuan."""


class NamaBarangTidakValid(DataKiosTidakValid):
    """Nama barang kosong."""


class HargaPokokTidakValid(DataKiosTidakValid):
    """Harga pokok di luar rentang wajar atau gagal dibaca dari teks rupiah."""


class JumlahStokTidakValid(DataKiosTidakValid):
    """Jumlah stok awal, penambahan, atau pengurangan tidak valid."""


class FormatBarisKiosRusak(DataKiosTidakValid):
    """Format baris teks data barang tidak memiliki bagian yang lengkap."""


class AturanKiosDilanggar(KiosError):
    """Masukan sah secara bentuk, tetapi melanggar aturan usaha kios."""


class StokKiosTidakCukup(AturanKiosDilanggar):
    """Jumlah barang yang diambil atau dijual melebihi sisa stok di kios."""


class HargaJualRugi(AturanKiosDilanggar):
    """Harga jual promo berada di bawah harga pokok sehingga merugikan kios."""


class BarangDiarsipkan(AturanKiosDilanggar):
    """Barang yang sudah diarsipkan tidak dapat diubah stok atau harganya."""