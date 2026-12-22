"""Model gerobak dorong sebagai contoh penerapan duck typing."""

from src.model.galat import HariTidakValid, TarifTidakValid


class GerobakDorong:
    """Gerobak dorong yang dapat disewakan tanpa mewarisi AlatTani."""

    def __init__(self, tarif_harian: int) -> None:
        if tarif_harian <= 0:
            raise TarifTidakValid("tarif harian harus lebih dari nol")

        self._tarif_harian = tarif_harian

    @property
    def nama(self) -> str:
        """Mengembalikan nama objek sewaan."""
        return "Gerobak Dorong"

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa gerobak dorong."""
        if jumlah_hari <= 0:
            raise HariTidakValid("jumlah hari harus lebih dari nol")

        return self._tarif_harian * jumlah_hari
