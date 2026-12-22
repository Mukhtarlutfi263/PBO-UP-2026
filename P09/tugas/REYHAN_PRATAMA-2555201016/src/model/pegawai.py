
class Pegawai:
    """Kelas dasar untuk semua jenis pegawai."""

    def __init__(self, nama: str, gaji: int) -> None:
        if not nama.strip():
            raise ValueError("Nama pegawai tidak boleh kosong")

        if gaji < 0:
            raise ValueError("Gaji tidak boleh negatif")

        self._nama = nama
        self._gaji = gaji

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def gaji(self) -> int:
        return self._gaji

    def hitung_penghasilan(self) -> int:
        """Mengembalikan penghasilan pegawai."""
        return self.gaji
