"""Model domain untuk barang dagangan UMKM Kios Pertanian di Bangkinang."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final

from src.model.galat_kios import (
    AturanKiosDilanggar,
    BarangDiarsipkan,
    DataKiosTidakValid,
    FormatBarisKiosRusak,
    HargaJualRugi,
    HargaPokokTidakValid,
    JumlahStokTidakValid,
    KiosError,
    KodeBarangTidakValid,
    NamaBarangTidakValid,
    StokKiosTidakCukup,
)


class Kios:
    """Mengelola data produk beserta harga pokok, stok, dan harga jualnya."""

    PERSEN_MARGIN_UNTUNG: Final[int] = 20
    BATAS_HARGA_POKOK_MAKS: Final[int] = 2_000_000
    PEMISAH_BARIS: Final[str] = "|"

    _total_produk_terdaftar: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_pokok: int,
        stok: int = 0,
    ) -> None:
        """Membuat objek barang kios dengan validasi data awal."""
        if not kode.strip():
            raise KodeBarangTidakValid("Kode barang tidak boleh kosong.")
        if not nama.strip():
            raise NamaBarangTidakValid("Nama barang tidak boleh kosong.")
        if stok < 0:
            raise JumlahStokTidakValid(
                f"Stok awal tidak boleh minus, diterima {stok}."
            )

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._harga_pokok = 0
        self._stok = stok
        self._diarsipkan = False

        self.harga_pokok = harga_pokok
        Kios._total_produk_terdaftar += 1

    @property
    def kode(self) -> str:
        """Mengembalikan kode barang."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama barang."""
        return self._nama

    @property
    def harga_pokok(self) -> int:
        """Mengembalikan harga pokok barang."""
        return self._harga_pokok

    @harga_pokok.setter
    def harga_pokok(self, nilai: int) -> None:
        """Mengatur harga pokok dengan memeriksa status arsip dan kewajaran."""
        if self._diarsipkan:
            raise BarangDiarsipkan(
                f"Barang [{self._kode}] sudah diarsipkan dan harganya terkunci."
            )
        if not Kios.cek_harga_valid(nilai):
            raise HargaPokokTidakValid(
                f"Harga pokok {nilai} tidak valid (harus 1 s.d. {Kios.BATAS_HARGA_POKOK_MAKS})."
            )
        self._harga_pokok = nilai

    @property
    def stok(self) -> int:
        """Mengembalikan jumlah stok tersedia."""
        return self._stok

    @property
    def diarsipkan(self) -> bool:
        """Mengembalikan status arsip barang."""
        return self._diarsipkan

    def arsipkan(self) -> None:
        """Menandai barang sebagai diarsipkan sehingga tidak dapat diubah lagi."""
        self._diarsipkan = True

    def tambah_stok(self, jumlah: int) -> None:
        """Menambah stok barang ke gudang kios."""
        if self._diarsipkan:
            raise BarangDiarsipkan(
                f"Barang [{self._kode}] sudah diarsipkan dan tidak dapat ditambah stok."
            )
        if jumlah <= 0:
            raise JumlahStokTidakValid(
                f"Jumlah penambahan stok harus lebih dari nol, diterima {jumlah}."
            )
        self._stok += jumlah

    def kurangi_stok(self, jumlah: int) -> None:
        """Mengurangi stok barang saat terjadi penjualan."""
        if self._diarsipkan:
            raise BarangDiarsipkan(
                f"Barang [{self._kode}] sudah diarsipkan dan tidak dapat dijual."
            )
        if jumlah <= 0:
            raise JumlahStokTidakValid(
                f"Jumlah pengurangan stok harus lebih dari nol, diterima {jumlah}."
            )
        if jumlah > self._stok:
            raise StokKiosTidakCukup(
                f"Stok {self._nama} tersisa {self._stok}, tidak cukup untuk {jumlah}."
            )
        self._stok -= jumlah

    def hitung_harga_jual(self) -> int:
        """Menghitung harga jual berdasarkan persentase margin keuntungan."""
        laba = self._harga_pokok * Kios.PERSEN_MARGIN_UNTUNG // 100
        return self._harga_pokok + laba

    def validasi_harga_promo(self, harga_promo: int) -> int:
        """Memastikan harga promo tidak lebih rendah dari harga pokok."""
        if harga_promo <= 0:
            raise HargaPokokTidakValid(
                f"Harga promo harus lebih dari nol, diterima {harga_promo}."
            )
        if harga_promo < self._harga_pokok:
            raise HargaJualRugi(
                f"Harga promo Rp{harga_promo:,} lebih rendah dari modal Rp{self._harga_pokok:,}."
            )
        return harga_promo

    @contextmanager
    def sesi_pembaruan(self) -> Iterator["Kios"]:
        """Menjamin pembaruan data barang tidak tertinggal setengah jadi bila gagal."""
        harga_semula = self._harga_pokok
        stok_semula = self._stok
        arsip_semula = self._diarsipkan
        try:
            yield self
        except Exception:
            self._harga_pokok = harga_semula
            self._stok = stok_semula
            self._diarsipkan = arsip_semula
            raise

    def format_baris_tabel(self) -> str:
        """Mencetak baris produk berformat rapi menggunakan f-string alignment."""
        return (
            f"[{self._kode:<6}] {self._nama:<18} | "
            f"Modal: Rp{self._harga_pokok:>8,} | "
            f"Jual: Rp{self.hitung_harga_jual():>8,}"
        )

    @staticmethod
    def cek_harga_valid(nilai: int) -> bool:
        """Pemeriksaan kewajaran harga pokok."""
        return 0 < nilai <= Kios.BATAS_HARGA_POKOK_MAKS

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Membaca tulisan rupiah bergaya Indonesia menjadi bilangan bulat."""
        bersih = teks.strip().replace("Rp", "").replace(".", "").replace(" ", "")
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise HargaPokokTidakValid(
                f"Harga tidak dapat dibaca dari '{teks}'."
            ) from penyebab

    @classmethod
    def dari_teks_pembatas(cls, baris: str) -> "Kios":
        """Membangun objek dari format teks: KODE|NAMA|HARGA."""
        elemen = baris.strip().split(cls.PEMISAH_BARIS)
        if len(elemen) != 3:
            raise FormatBarisKiosRusak(
                f"Format baris harus 3 bagian terpisah '{cls.PEMISAH_BARIS}', diterima {len(elemen)}."
            )

        kd, nm, hg = elemen
        harga = cls.baca_rupiah(hg)
        return cls(kd, nm, harga)

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah total produk yang telah dibuat."""
        return cls._total_produk_terdaftar


def terjemahkan_galat_kios(galat: KiosError) -> str:
    """Mengubah objek galat kios menjadi kalimat jelas bagi pemilik kios."""
    try:
        raise galat
    except KodeBarangTidakValid:
        return "Kode barang tidak boleh kosong. Silakan isi kode barang."
    except NamaBarangTidakValid:
        return "Nama barang tidak boleh kosong. Silakan isi nama barang."
    except HargaPokokTidakValid:
        return "Harga tidak valid. Masukkan angka rupiah antara Rp1 sampai Rp2.000.000."
    except JumlahStokTidakValid:
        return "Jumlah stok harus lebih dari nol. Silakan periksa kembali angkanya."
    except FormatBarisKiosRusak:
        return "Format baris data rusak. Gunakan pemisah KODE|NAMA|HARGA."
    except DataKiosTidakValid:
        return "Data yang dimasukkan salah format. Silakan periksa dan ketik ulang."
    except StokKiosTidakCukup:
        return "Penjualan ditolak karena sisa stok barang di kios tidak mencukupi."
    except HargaJualRugi:
        return "Harga promo ditolak karena lebih rendah dari harga pokok."
    except BarangDiarsipkan:
        return "Perubahan ditolak karena barang ini sudah diarsipkan."
    except AturanKiosDilanggar:
        return "Tindakan ditolak karena melanggar aturan usaha kios."
    except KiosError:
        return "Terjadi kesalahan pada sistem pengelolaan kios."