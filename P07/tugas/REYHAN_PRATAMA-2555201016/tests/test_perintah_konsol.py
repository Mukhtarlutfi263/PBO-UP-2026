from src.ui.perintah_konsol import terjemahkan_perintah


def test_perintah_rekap() -> None:
    assert terjemahkan_perintah("rekap") == "rekap"


def test_perintah_tertinggi() -> None:
    assert terjemahkan_perintah("tertinggi") == "tertinggi"


def test_perintah_terendah() -> None:
    assert terjemahkan_perintah("terendah") == "terendah"


def test_perintah_total() -> None:
    assert terjemahkan_perintah("total") == "total"


def test_perintah_bantuan() -> None:
    assert terjemahkan_perintah("bantuan") == "bantuan"


def test_perintah_pegawai() -> None:
    assert terjemahkan_perintah("pegawai Reyhan") == "pegawai:reyhan"


def test_perintah_kosong() -> None:
    assert terjemahkan_perintah("") == "kosong"


def test_perintah_tidak_dikenal() -> None:
    assert terjemahkan_perintah("hapus") == "tidak_dikenal"


def test_perintah_spasi() -> None:
    assert terjemahkan_perintah("  rekap  ") == "rekap"


def test_perintah_huruf_besar() -> None:
    assert terjemahkan_perintah("TOTAL") == "total"

def test_perintah_tidak_dikenal_simpan() -> None:
    assert terjemahkan_perintah("simpan") == "tidak_dikenal"


def test_perintah_tidak_dikenal_keluar() -> None:
    assert terjemahkan_perintah("keluar") == "tidak_dikenal"


def test_perintah_tidak_dikenal_cetak() -> None:
    assert terjemahkan_perintah("cetak") == "tidak_dikenal"


def test_perintah_tidak_dikenal_hapus_semua() -> None:
    assert terjemahkan_perintah("hapus semua") == "tidak_dikenal"


def test_perintah_tidak_dikenal_angka() -> None:
    assert terjemahkan_perintah("12345") == "tidak_dikenal"
