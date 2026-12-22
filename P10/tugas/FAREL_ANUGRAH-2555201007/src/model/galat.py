"""Hierarki eksepsi khusus untuk aplikasi Sipala."""


class SipalaError(Exception):
    """Kelas dasar seluruh eksepsi aplikasi Sipala."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Kesalahan akibat data yang tidak valid."""


class TarifTidakValid(DataTidakValid):
    """Tarif alat tidak memenuhi ketentuan."""


class NikTidakValid(DataTidakValid):
    """NIK penyewa tidak valid."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari sewa tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Baris data tidak memiliki format yang benar."""


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Pelanggaran terhadap aturan operasional usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat sudah tercatat dalam transaksi sewa."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melebihi batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi tidak dapat diubah karena statusnya terkunci."""
