"""Hierarki pengecualian untuk domain SIPALA."""


class SipalaError(Exception):
    """Kelas dasar seluruh kesalahan pada sistem SIPALA."""


class DataTidakValid(SipalaError, ValueError): # noqa: N818
    """Kesalahan akibat data yang tidak valid."""


class TarifTidakValid(DataTidakValid):
    """Kesalahan akibat tarif yang tidak valid."""


class NikTidakValid(DataTidakValid):
    """Kesalahan akibat NIK yang tidak valid."""


class HariTidakValid(DataTidakValid):
    """Kesalahan akibat jumlah hari yang tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Kesalahan akibat nomor telepon yang tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Kesalahan akibat format baris pendataan yang rusak."""


class AturanUsahaDilanggar(SipalaError): # noqa: N818
    """Kesalahan akibat pelanggaran aturan usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Kesalahan ketika alat sudah tercatat dalam transaksi sewa."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Kesalahan ketika batas jumlah alat terlampaui."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Kesalahan ketika transaksi tidak dapat diubah."""
