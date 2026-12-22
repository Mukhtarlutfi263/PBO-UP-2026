"""Hierarki eksepsi khusus untuk pengelolaan Kios."""


class KiosError(Exception):
    """Kelas dasar seluruh eksepsi Kios."""


class DataKiosTidakValidError(KiosError, ValueError):
    """Kesalahan akibat data produk yang tidak valid."""


class KodeProdukTidakValidError(DataKiosTidakValidError):
    """Kode produk kosong atau tidak valid."""


class NamaProdukTidakValidError(DataKiosTidakValidError):
    """Nama produk kosong atau tidak valid."""


class HargaProdukTidakValidError(DataKiosTidakValidError):
    """Harga produk tidak memenuhi ketentuan."""


class StokAwalTidakValidError(DataKiosTidakValidError):
    """Stok awal produk tidak valid."""


class BarisKiosTidakValidError(DataKiosTidakValidError):
    """Format baris produk tidak dapat dibaca."""


class AturanKiosDilanggarError(KiosError):
    """Pelanggaran terhadap aturan operasional Kios."""


class PenambahanStokTidakValidError(AturanKiosDilanggarError):
    """Jumlah penambahan stok tidak valid."""


class PenguranganStokTidakValidError(AturanKiosDilanggarError):
    """Jumlah pengurangan stok tidak valid."""


class StokTidakMencukupiError(AturanKiosDilanggarError):
    """Stok tidak mencukupi untuk pengurangan."""
