
"""Hierarki pengecualian untuk pengelolaan kios."""


class KiosError(Exception):
    """Pengecualian dasar untuk sistem kios."""


class DataTidakValid(KiosError, ValueError):  # noqa: N818
    """Kesalahan pada data yang dimasukkan."""


class AturanUsahaDilanggar(KiosError):  # noqa: N818
    """Pelanggaran aturan dalam kegiatan usaha."""

class KodeProdukTidakValid(DataTidakValid):
    """Kode produk kosong atau tidak valid."""


class NamaProdukTidakValid(DataTidakValid):
    """Nama produk kosong atau tidak valid."""


class HargaTidakValid(DataTidakValid):
    """Harga produk tidak valid."""


class StokTidakValid(DataTidakValid):
    """Jumlah stok tidak valid."""


class FormatDataProdukRusak(DataTidakValid):
    """Format data produk tidak sesuai."""


class MarginTidakWajar(DataTidakValid):
    """Margin keuntungan produk tidak wajar."""


class ProdukSudahTerdaftar(AturanUsahaDilanggar):
    """Kode produk sudah digunakan dalam katalog."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi tidak dapat diubah karena terkunci."""
