
"""Pengelolaan produk dan katalog Kios UMKM Bangkinang."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import ClassVar, Final

from src.pengecualian import (
    DataTidakValid,
    FormatDataProdukRusak,
    HargaTidakValid,
    KodeProdukTidakValid,
    MarginTidakWajar,
    NamaProdukTidakValid,
    ProdukSudahTerdaftar,
    StokTidakValid,
    TransaksiTerkunci,
)


class Kios:
    """Kelas untuk mengelola barang yang dijual di kios."""

    MARGIN_MINIMUM: Final[float] = 0.10
    MARGIN_MAKSIMUM: Final[float] = 1.00
    NAMA_KIOS: Final[str] = "Kios UMKM Bangkinang"
    JUMLAH_BAGIAN_CSV: Final[int] = 5

    _jumlah_terdaftar: ClassVar[int] = 0

    def __init__(
        self,
        kode: str,
        nama_produk: str,
        harga_modal: int,
        harga_jual: int,
        stok: int,
    ) -> None:
        if not kode.strip():
            raise KodeProdukTidakValid(
                "Kode produk tidak boleh kosong."
            )

        if not nama_produk.strip():
            raise NamaProdukTidakValid(
                "Nama produk tidak boleh kosong."
            )

        if harga_modal <= 0:
            raise HargaTidakValid(
                "Harga modal harus lebih dari nol."
            )

        if harga_jual <= 0:
            raise HargaTidakValid(
                "Harga jual harus lebih dari nol."
            )

        if stok < 0:
            raise StokTidakValid(
                "Stok tidak boleh negatif."
            )

        if not self.harga_wajar(harga_modal, harga_jual):
            raise MarginTidakWajar(
                "Harga jual tidak wajar."
            )

        self._kode = kode.strip()
        self._nama_produk = nama_produk.strip()
        self._harga_modal = harga_modal
        self._harga_jual = harga_jual
        self._stok = stok

        Kios._jumlah_terdaftar += 1

    @staticmethod
    def harga_wajar(harga_modal: int, harga_jual: int) -> bool:
        """Memeriksa apakah harga jual masuk batas keuntungan."""
        if harga_modal <= 0 or harga_jual <= 0:
            return False

        margin = (harga_jual - harga_modal) / harga_modal

        return (
            Kios.MARGIN_MINIMUM
            <= margin
            <= Kios.MARGIN_MAKSIMUM
        )

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Mengubah teks rupiah menjadi bilangan bulat."""
        try:
            nilai = teks.strip().replace("Rp", "").replace("rp", "")
            nilai = nilai.replace(".", "").replace(" ", "")
            return int(nilai)

        except ValueError as penyebab:
            raise HargaTidakValid(
                f"Format harga tidak valid: {teks!r}."
            ) from penyebab

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Kios:
        """Membuat produk berdasarkan satu baris data."""
        bagian = baris.strip().split("|")

        if len(bagian) != cls.JUMLAH_BAGIAN_CSV:
            raise FormatDataProdukRusak(
                "Format data produk harus terdiri dari lima bagian."
            )

        kode, nama, modal, jual, stok = bagian

        try:
            harga_modal = cls.baca_rupiah(modal)
            harga_jual = cls.baca_rupiah(jual)
            jumlah_stok = int(stok.strip())
        except ValueError as penyebab:
            raise FormatDataProdukRusak(
                "Harga atau stok pada data produk tidak valid."
            ) from penyebab

        return cls(
            kode=kode.strip(),
            nama_produk=nama.strip(),
            harga_modal=harga_modal,
            harga_jual=harga_jual,
            stok=jumlah_stok,
        )

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah produk yang pernah dibuat."""
        return cls._jumlah_terdaftar

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama_produk(self) -> str:
        return self._nama_produk

    @property
    def harga_modal(self) -> int:
        return self._harga_modal

    @property
    def harga_jual(self) -> int:
        return self._harga_jual

    @property
    def stok(self) -> int:
        return self._stok


class KatalogProduk:
    """Mengelola kumpulan produk yang terdaftar di kios."""

    def __init__(self) -> None:
        self._produk: list[Kios] = []

    def tambah(self, produk: Kios) -> None:
        """Menambahkan produk ke katalog."""
        for item in self._produk:
            if item.kode == produk.kode:
                raise ProdukSudahTerdaftar(
                    "Kode produk sudah terdaftar."
                )

        self._produk.append(produk)

    def semua_produk(self) -> list[Kios]:
        """Mengembalikan daftar produk di katalog."""
        return list(self._produk)

    def cari(self, kode: str) -> Kios | None:
        """Mencari produk berdasarkan kode."""
        for produk in self._produk:
            if produk.kode == kode:
                return produk
        return None

    @contextmanager
    def transaksi(self) -> Iterator[KatalogProduk]:
        """Menjalankan transaksi dan mengembalikan katalog jika gagal."""
        semula = list(self._produk)

        try:
            yield self
        except Exception:
            self._produk = semula
            raise


def pesan_untuk_pemilik(error: Exception) -> str:
    """Mengubah pengecualian menjadi pesan yang mudah dipahami."""

    daftar_pesan = (
        (
            KodeProdukTidakValid,
            "Periksa kembali kode produk yang dimasukkan.",
        ),
        (
            NamaProdukTidakValid,
            "Nama produk harus diisi terlebih dahulu.",
        ),
        (
            HargaTidakValid,
            "Periksa kembali penulisan harga produk.",
        ),
        (
            StokTidakValid,
            "Jumlah stok tidak boleh bernilai negatif.",
        ),
        (
            MarginTidakWajar,
            "Harga jual harus mengikuti batas keuntungan kios.",
        ),
        (
            FormatDataProdukRusak,
            "Periksa kembali format data produk.",
        ),
        (
            ProdukSudahTerdaftar,
            "Gunakan kode produk yang berbeda.",
        ),
        (
            TransaksiTerkunci,
            "Transaksi sedang terkunci dan tidak dapat diubah.",
        ),
        (
            DataTidakValid,
            "Data produk belum sesuai ketentuan.",
        ),
    )

    for jenis_error, pesan in daftar_pesan:
        if isinstance(error, jenis_error):
            return pesan

    return "Terjadi kesalahan pada sistem kios."
