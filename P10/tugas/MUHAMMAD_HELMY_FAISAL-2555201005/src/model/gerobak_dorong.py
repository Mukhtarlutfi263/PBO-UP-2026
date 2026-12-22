"""Model domain: gerobak dorong milik desa yang memenuhi kontrak Sewaan."""

from src.model.galat import DataTidakValid, HariTidakValid, TarifTidakValid


class GerobakDorong:
    """Gerobak milik desa. Bukan turunan AlatTani."""

    def __init__(
        self,
        tarif_harian: int,
        kode: str = "GD-01",
        nama: str = "Gerobak Dorong",
    ) -> None:
        """Membuat objek gerobak dorong dengan tarif harian."""
        if tarif_harian <= 0:
            raise TarifTidakValid("tarif harian harus lebih dari nol")
        if not kode.strip():
            raise DataTidakValid("kode gerobak tidak boleh kosong")
        if not nama.strip():
            raise DataTidakValid("nama gerobak tidak boleh kosong")

        self._tarif_harian = tarif_harian
        self._kode = kode.strip()
        self._nama = nama.strip()

    @property
    def kode(self) -> str:
        """Mengembalikan kode gerobak."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama gerobak."""
        return self._nama

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa gerobak berdasarkan jumlah hari."""
        if jumlah_hari < 0:
            raise HariTidakValid("jumlah hari tidak boleh minus")
        return self._tarif_harian * jumlah_hari

    def keterangan(self) -> str:
        """Mengembalikan keterangan singkat gerobak."""
        return f"[{self._kode}] {self._nama}"