"""Model gerobak dorong yang memenuhi kontrak Sewaan."""


class GerobakDorong:
    """Mewakili gerobak dorong yang dapat disewakan."""

    def __init__(self, tarif_harian: int) -> None:
        if tarif_harian <= 0:
            raise ValueError("Tarif harus lebih dari nol")

        self._tarif_harian = tarif_harian

    @property
    def kode(self) -> str:
        return "GD-01"

    @property
    def nama(self) -> str:
        return "Gerobak Dorong"

    def biaya_sewa(self, jumlah_hari: int) -> int:
        if jumlah_hari <= 0:
            raise ValueError("Jumlah hari sewa minimal 1")

        return self._tarif_harian * jumlah_hari

    def keterangan(self) -> str:
        return (
            f"[{self.kode}] {self.nama} - "
            f"Rp{self._tarif_harian:,}/hari"
        )
