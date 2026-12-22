"""Hierarki eksepsi domain Kios UMKM Bangkinang."""


class KiosError(Exception):
    """Induk seluruh kegagalan yang berasal dari aturan operasional Kios."""


class DataKiosTidakValid(KiosError, ValueError):
    """Masukan tidak memenuhi bentuk atau rentang nilai yang sah."""


class KodeProdukTidakValid(DataKiosTidakValid):
    """Kode produk kosong atau tidak sesuai ketentuan."""


class NamaProdukTidakValid(DataKiosTidakValid):
    """Nama produk kosong."""


class HargaModalTidakValid(DataKiosTidakValid):
    """Harga modal di luar batas wajar atau bukan angka sah."""


class BarisKiosRusak(DataKiosTidakValid):
    """Format baris pendataan tidak terdiri dari tiga bagian sah."""


class AturanKiosDilanggar(KiosError):
    """Masukan sah secara bentuk, tetapi melanggar aturan usaha Kios."""


class StokTidakCukup(AturanKiosDilanggar):
    """Jumlah pengurangan stok melebihi stok yang tersedia di kios."""


class ProdukTerkunci(AturanKiosDilanggar):
    """Produk sudah dinonaktifkan sehingga harga maupun stok tidak boleh diubah."""


class BatasKatalogTerlampaui(AturanKiosDilanggar):
    """Jumlah produk dalam katalog kios sudah mencapai batas maksimal."""