"""Pengujian kontrak struktural Sewaan."""

from src.model.alat_tani import AlatTani
from src.model.gerobak_dorong import GerobakDorong
from src.model.sewaan import Sewaan
from src.model.traktor import Traktor


def test_gerobak_memenuhi_kontrak_tapi_bukan_turunan() -> None:
    """GerobakDorong memenuhi Sewaan tanpa menjadi turunan AlatTani."""
    gerobak = GerobakDorong(20_000)

    assert isinstance(gerobak, Sewaan)
    assert not isinstance(gerobak, AlatTani)


def test_turunan_alat_tani_juga_memenuhi_sewaan() -> None:
    """Seluruh turunan AlatTani otomatis memenuhi kontrak Sewaan."""
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)
    assert isinstance(traktor, Sewaan)


def test_objek_tanpa_method_wajib_tidak_memenuhi_sewaan() -> None:
    """Objek yang kekurangan anggota kontrak ditolak oleh pemeriksaan Sewaan."""

    class BukanSewaan:
        """Kelas tidak lengkap untuk menguji penolakan Protocol."""

        @property
        def kode(self) -> str:
            """Hanya memiliki properti kode."""
            return "X-01"

    assert not isinstance(BukanSewaan(), Sewaan)