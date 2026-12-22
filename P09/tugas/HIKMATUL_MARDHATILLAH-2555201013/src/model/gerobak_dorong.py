"""Model gerobak dorong yang dapat disewakan."""


class GerobakDorong:
    """Gerobak dorong sederhana dengan tarif sewa harian."""

    def __init__(self, kode: str, nama: str, tarif_harian: int) -> None:
        """Membuat objek gerobak dorong."""
        if not kode.strip():
            raise ValueError("kode tidak boleh kosong")
        if tarif_harian <= 0:
            raise ValueError("tarif harus lebih dari nol")

        self._kode = kode
        self._nama = nama
        self._tarif_harian = tarif_harian

    @property
    def kode(self) -> str:
        """Kode gerobak."""
        return self._kode

    @property
    def nama(self) -> str:
        """Nama gerobak."""
        return self._nama

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa gerobak."""
        return self._tarif_harian * jumlah_hari

    def keterangan(self) -> str:
        """Mengembalikan keterangan gerobak."""
        return (
            f"[{self._kode}] {self._nama} — "
            f"Rp{self._tarif_harian:,}/hari"
        )
