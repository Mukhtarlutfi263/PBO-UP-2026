"""Objek nilai untuk menyimpan kontak petugas."""

from dataclasses import dataclass

from src.model.galat import DataTidakValid


@dataclass(frozen=True)
class KontakPetugas:
    """Informasi kontak petugas yang tidak dapat diubah."""

    email: str
    alamat_kantor: str

    def __post_init__(self) -> None:
        if "@" not in self.email:
            raise DataTidakValid("Email petugas tidak valid")

        if not self.alamat_kantor.strip():
            raise DataTidakValid("Alamat kantor tidak boleh kosong")

    @property
    def email_lengkap(self) -> str:
        """Mengembalikan email petugas."""
        return self.email

    @property
    def lokasi_kantor(self) -> str:
        """Mengembalikan alamat kantor."""
        return self.alamat_kantor
