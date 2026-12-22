import pytest

from src.model.alamat import Alamat
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


def buat_penyewa() -> Penyewa:
    alamat = Alamat("Dusun I", "Kuok", "Kuok")
    return Penyewa("Budi", "1401010101010001", alamat)


def buat_alat(kode: str = "AT01") -> Traktor:
    return Traktor(kode, "Traktor", 150_000, 8)


def buat_sewa() -> Sewa:
    return Sewa("SW001", buat_penyewa())


def test_sewa_valid() -> None:
    sewa = buat_sewa()
    assert sewa.nomor == "SW001"
    assert sewa.penyewa is not None
    assert sewa.status is StatusSewa.DIPESAN


def test_nomor_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Sewa("   ", buat_penyewa())


def test_baris_awalnya_kosong() -> None:
    assert buat_sewa().baris == []


def test_tambah_satu_alat() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(), 2)
    assert len(sewa.baris) == 1


def test_tambah_beberapa_alat() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat("AT01"), 2)
    sewa.tambah_alat(buat_alat("AT02"), 3)
    assert len(sewa.baris) == 2


def test_duplikasi_kode_alat_ditolak() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat("AT01"), 2)
    with pytest.raises(ValueError):
        sewa.tambah_alat(buat_alat("AT01"), 3)


def test_batas_maksimal_sepuluh_alat() -> None:
    sewa = buat_sewa()
    for nomor in range(10):
        sewa.tambah_alat(buat_alat(f"AT{nomor:02}"), 1)
    assert len(sewa.baris) == 10


def test_alat_ke_sebelas_ditolak() -> None:
    sewa = buat_sewa()
    for nomor in range(10):
        sewa.tambah_alat(buat_alat(f"AT{nomor:02}"), 1)
    with pytest.raises(ValueError):
        sewa.tambah_alat(buat_alat("AT10"), 1)


def test_total_sewa_kosong() -> None:
    assert buat_sewa().total() == 0


def test_total_satu_alat() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(), 3)
    assert sewa.total() == 750_000


def test_total_beberapa_alat() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat("AT01"), 3)
    sewa.tambah_alat(
        Traktor("AT02", "Traktor Kedua", 200_000, 8), 2
    )
    assert sewa.total() == 1_350_000

def test_nota_memuat_nomor_sewa() -> None:
    assert "SW001" in buat_sewa().nota()


def test_nota_memuat_identitas_penyewa() -> None:
    assert "Budi" in buat_sewa().nota()


def test_nota_memuat_total() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(), 2)
    assert "Rp500.000" in sewa.nota()


def test_nota_memuat_nama_alat() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_alat(), 1)
    assert "Traktor" in sewa.nota()


def test_biaya_snapshot_dipakai_dalam_total() -> None:
    alat = buat_alat()
    sewa = buat_sewa()
    sewa.tambah_alat(alat, 2)
    alat.tarif_harian = 200_000
    assert sewa.total() == 500_000


def test_status_dapat_berubah() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.BERJALAN)
    assert sewa.status is StatusSewa.BERJALAN


def test_status_selesai_tidak_dapat_diubah() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.SELESAI)
    with pytest.raises(ValueError):
        sewa.ubah_status(StatusSewa.BERJALAN)


def test_status_batal_tidak_dapat_diubah() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.BATAL)
    with pytest.raises(ValueError):
        sewa.ubah_status(StatusSewa.DIPESAN)


def test_transaksi_selesai_tidak_dapat_ditambah() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.SELESAI)
    with pytest.raises(ValueError):
        sewa.tambah_alat(buat_alat(), 1)


def test_transaksi_batal_tidak_dapat_ditambah() -> None:
    sewa = buat_sewa()
    sewa.ubah_status(StatusSewa.BATAL)
    with pytest.raises(ValueError):
        sewa.tambah_alat(buat_alat(), 1)


def test_status_enum_menolak_nilai_tidak_dikenal() -> None:
    with pytest.raises(ValueError):
        StatusSewa("seleai")
