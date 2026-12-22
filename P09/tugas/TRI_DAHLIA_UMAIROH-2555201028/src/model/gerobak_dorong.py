from src.model.sewaan import Sewaan


class GerobakDorong:
    """Gerobak milik desa yang memenuhi kontrak Sewaan."""

    def __init__(self, tarif_harian: int) -> None:
        if tarif_harian <= 0:
            raise ValueError("Tarif harian harus lebih dari nol.")
        self._tarif_harian = tarif_harian

    @property
    def kode(self) -> str:
        return "GD-01"

    @property
    def nama(self) -> str:
        return "Gerobak Dorong"

    def biaya_sewa(self, jumlah_hari: int) -> int:
        if jumlah_hari <= 0:
            raise ValueError("Lama sewa minimal 1 hari.")
        return self._tarif_harian * jumlah_hari

    def keterangan(self) -> str:
        return f"[{self.kode}] {self.nama}"
