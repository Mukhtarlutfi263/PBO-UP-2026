"""Model data untuk satu jenis produk di UMKM Kios Bangkinang."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final

from src.model.galat_kios import (
    AturanKiosDilanggar,
    BarisKiosRusak,
    BatasKatalogTerlampaui,
    DataKiosTidakValid,
    HargaModalTidakValid,
    KiosError,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    ProdukTerkunci,
    StokTidakCukup,
)


class Kios:
    """Model data untuk satu jenis produk di UMKM Kios Bangkinang."""

    PERSEN_LABA_MINIMUM: Final[int] = 15
    HARGA_MODAL_MAKS: Final[int] = 1_000_000
    PEMISAH_DATA: Final[str] = ";"

    _jumlah_macam_produk: int = 0

    def __init__(self, kode: str, nama: str, modal: int, stok: int = 0) -> None:
        if not kode.strip():
            raise KodeProdukTidakValid("Kode produk tidak boleh kosong.")
        if not nama.strip():
            raise NamaProdukTidakValid("Nama produk tidak boleh kosong.")
        if stok < 0:
            raise DataKiosTidakValid("Stok awal tidak boleh minus.")

        self._kode = kode
        self._nama = nama
        self._modal = 0
        self._stok = stok
        self._aktif = True
        self.modal = modal

        Kios._jumlah_macam_produk += 1

    @property
    def kode(self) -> str:
        """Kode unik produk."""
        return self._kode

    @property
    def nama(self) -> str:
        """Nama produk."""
        return self._nama

    @property
    def modal(self) -> int:
        """Harga modal satuan produk."""
        return self._modal

    @modal.setter
    def modal(self, nilai: int) -> None:
        if not self._aktif:
            raise ProdukTerkunci(f"Produk '{self._nama}' nonaktif, harga tidak dapat diubah.")
        if not Kios.harga_masuk_akal(nilai):
            raise HargaModalTidakValid(
                f"Harga modal {nilai} ditolak (batas: 1 - {Kios.HARGA_MODAL_MAKS})."
            )
        self._modal = nilai

    @property
    def stok(self) -> int:
        """Jumlah stok barang tersedia di kios."""
        return self._stok

    @property
    def aktif(self) -> bool:
        """Status apakah produk masih aktif dijual."""
        return self._aktif

    def nonaktifkan(self) -> None:
        """Mengunci produk agar tidak lagi diubah harga maupun stoknya."""
        if not self._aktif:
            raise ProdukTerkunci(f"Produk '{self._nama}' sudah berstatus nonaktif.")
        self._aktif = False

    def tambah_stok(self, jumlah: int) -> None:
        """Menambah stok barang saat kulakan tiba."""
        if not self._aktif:
            raise ProdukTerkunci(f"Produk '{self._nama}' nonaktif, stok tidak dapat ditambah.")
        if jumlah <= 0:
            raise DataKiosTidakValid("Jumlah penambahan stok harus lebih dari nol.")
        self._stok += jumlah

    def kurangi_stok(self, jumlah: int) -> None:
        """Mengurangi stok barang saat terjual."""
        if not self._aktif:
            raise ProdukTerkunci(f"Produk '{self._nama}' nonaktif, stok tidak dapat dikurangi.")
        if jumlah <= 0:
            raise DataKiosTidakValid("Jumlah pengurangan stok harus lebih dari nol.")
        if jumlah > self._stok:
            raise StokTidakCukup(
                f"Stok '{self._nama}' tidak cukup (diminta {jumlah}, tersisa {self._stok})."
            )
        self._stok -= jumlah

    @contextmanager
    def pembaruan_paket(self) -> Iterator["Kios"]:
        """Menjamin pembaruan harga dan stok tidak tertinggal setengah jadi bila gagal."""
        modal_semula = self._modal
        stok_semula = self._stok
        aktif_semula = self._aktif
        try:
            yield self
        except Exception:
            self._modal = modal_semula
            self._stok = stok_semula
            self._aktif = aktif_semula
            raise

    def hitung_harga_jual(self) -> int:
        """Menghitung harga jual menggunakan margin persentase."""
        laba = self._modal * Kios.PERSEN_LABA_MINIMUM // 100
        return self._modal + laba

    def daftar_tampil(self) -> str:
        """Pemformatan teks rapi menggunakan f-string untuk daftar harga rak."""
        return (
            f"[{self._kode:<5}] {self._nama:<15} | "
            f"Modal: Rp{self._modal:>7,} | Jual: Rp{self.hitung_harga_jual():>7,}"
        )

    @staticmethod
    def harga_masuk_akal(nilai: int) -> bool:
        """Memeriksa apakah harga wajar (tidak minus dan tidak lewat batas)."""
        return 0 < nilai <= Kios.HARGA_MODAL_MAKS

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Membaca tulisan rupiah bergaya Indonesia menjadi bilangan bulat."""
        bersih = teks.strip().replace("Rp", "").replace(".", "").replace(" ", "")
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise HargaModalTidakValid(
                f"Harga modal tidak dapat dibaca dari '{teks}'."
            ) from penyebab

    @classmethod
    def dari_baris_pendataan(cls, baris: str) -> "Kios":
        """Membangun objek dari baris berformat seperti: BRS01;Beras KuriK;15000"""
        potongan = baris.strip().split(cls.PEMISAH_DATA)
        if len(potongan) != 3:
            raise BarisKiosRusak(f"Baris harus 3 bagian, diterima {len(potongan)}.")

        kode, nama, harga_teks = potongan
        modal = cls.baca_rupiah(harga_teks)
        return cls(kode.strip(), nama.strip(), modal)

    @classmethod
    def total_produk_terdaftar(cls) -> int:
        """Mengembalikan total macam produk yang pernah didaftarkan."""
        return cls._jumlah_macam_produk


def terjemahkan_galat_kios(galat: KiosError) -> str:
    """Mengubah galat domain kios menjadi kalimat yang berguna bagi pemilik kios."""
    try:
        raise galat
    except HargaModalTidakValid:
        return "Harga modal tidak valid atau melebihi batas. Silakan ketik ulang angkanya."
    except KodeProdukTidakValid:
        return "Kode produk wajib diisi dengan benar."
    except NamaProdukTidakValid:
        return "Nama produk tidak boleh dikosongkan."
    except BarisKiosRusak:
        return "Format baris data salah. Pastikan terdiri dari kode, nama, dan harga."
    except DataKiosTidakValid:
        return "Data masukan salah bentuk. Silakan periksa dan ketik ulang."
    except StokTidakCukup:
        return "Transaksi ditolak karena stok barang di kios tidak mencukupi."
    except ProdukTerkunci:
        return "Produk sudah dinonaktifkan sehingga harga dan stok tidak dapat diubah lagi."
    except BatasKatalogTerlampaui:
        return "Kapasitas katalog produk kios sudah penuh."
    except AturanKiosDilanggar:
        return "Permintaan ditolak karena melanggar aturan usaha kios."
    except KiosError:
        return "Terjadi gangguan pada sistem pencatatan kios."