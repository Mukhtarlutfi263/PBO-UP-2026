class Pegawai:
    """Kelas induk pegawai instansi di Kabupaten Kampar."""

    def __init__(self, nip: str, nama: str, gaji_pokok: int) -> None:
        if not nip.strip():
            raise ValueError("NIP tidak boleh kosong")
        if not nama.strip():
            raise ValueError("Nama tidak boleh kosong")
        if gaji_pokok <= 0:
            raise ValueError(f"Gaji pokok harus lebih dari nol, diterima {gaji_pokok}")

        self._nip = nip
        self._nama = nama
        self._gaji_pokok = gaji_pokok

    @property
    def nip(self) -> str:
        return self._nip

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def gaji_pokok(self) -> int:
        return self._gaji_pokok

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Menghitung penghasilan dasar berdasarkan hari kerja."""
        if jumlah_hari <= 0:
            raise ValueError(f"Jumlah hari harus lebih dari nol, diterima {jumlah_hari}")
        return self._gaji_pokok * jumlah_hari

    def keterangan(self) -> str:
        return f"[{self._nip}] {self._nama} - Rp{self._gaji_pokok:,}/hari".replace(",", ".")

    def __str__(self) -> str:
        return self.keterangan()

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(nip={self._nip!r}, "
            f"nama={self._nama!r}, gaji_pokok={self._gaji_pokok!r})"
        )

    def __eq__(self, lain: object) -> bool:
        if not isinstance(lain, Pegawai):
            return NotImplemented
        return self._nip == lain._nip

    def __hash__(self) -> int:
        return hash(self._nip)