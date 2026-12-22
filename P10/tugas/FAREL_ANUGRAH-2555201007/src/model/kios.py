"""Model pengelolaan inventaris produk pada Kios."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import ClassVar, Final, NoReturn

from src.model.galat_kios import (
    BarisKiosTidakValidError,
    DataKiosTidakValidError,
    HargaProdukTidakValidError,
    KodeProdukTidakValidError,
    NamaProdukTidakValidError,
    PenambahanStokTidakValidError,
    PenguranganStokTidakValidError,
    StokAwalTidakValidError,
    StokTidakMencukupiError,
)

MIN_HARGA_MODAL: Final[int] = 1_000
MARGIN_MINIMUM: Final[float] = 0.15
JUMLAH_BAGIAN_BARIS: Final[int] = 5


class Kios:
    """Mewakili produk dan persediaan barang pada kios."""

    _jumlah_produk: ClassVar[int] = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_modal: int,
        harga_jual: int,
        stok: int,
    ) -> None:
        """Membuat produk setelah memvalidasi seluruh datanya."""
        if not kode.strip():
            raise KodeProdukTidakValidError("kode produk tidak boleh kosong")
        if not nama.strip():
            raise NamaProdukTidakValidError("nama produk tidak boleh kosong")
        if harga_modal < MIN_HARGA_MODAL:
            raise HargaProdukTidakValidError(
                "harga modal harus minimal Rp1.000"
            )
        if not self.harga_jual_wajar(harga_modal, harga_jual):
            raise HargaProdukTidakValidError(
                "harga jual belum memenuhi margin minimum"
            )
        if stok < 0:
            raise StokAwalTidakValidError("stok awal tidak boleh negatif")

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._harga_modal = harga_modal
        self._harga_jual = harga_jual
        self._stok = stok
        type(self)._jumlah_produk += 1

    @property
    def kode(self) -> str:
        """Mengembalikan kode produk."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama produk."""
        return self._nama

    @property
    def harga_modal(self) -> int:
        """Mengembalikan harga modal produk."""
        return self._harga_modal

    @property
    def harga_jual(self) -> int:
        """Mengembalikan harga jual produk."""
        return self._harga_jual

    @property
    def stok(self) -> int:
        """Mengembalikan jumlah stok produk."""
        return self._stok

    @staticmethod
    def harga_jual_wajar(harga_modal: int, harga_jual: int) -> bool:
        """Memeriksa apakah harga jual memenuhi margin minimum."""
        return harga_jual >= harga_modal * (1 + MARGIN_MINIMUM)

    @classmethod
    def jumlah_produk(cls) -> int:
        """Mengembalikan jumlah produk yang telah dibuat."""
        return cls._jumlah_produk

    @staticmethod
    def baca_harga(teks: str) -> int:
        """Mengubah teks harga Rupiah menjadi bilangan bulat."""
        bersih = teks.strip().replace("Rp", "").replace(".", "").replace(" ", "")
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise HargaProdukTidakValidError(
                f"format harga tidak valid: {teks!r}"
            ) from penyebab

    @classmethod
    def dari_baris(cls, baris: str) -> Kios:
        """Membuat produk dari lima bagian data yang dipisahkan titik koma."""
        bagian = [item.strip() for item in baris.split(";")]
        if len(bagian) != JUMLAH_BAGIAN_BARIS:
            raise BarisKiosTidakValidError(
                "baris produk harus memiliki tepat 5 bagian"
            )

        try:
            harga_modal = int(bagian[2])
            harga_jual = int(bagian[3])
            stok = int(bagian[4])
        except ValueError as penyebab:
            raise BarisKiosTidakValidError(
                "harga dan stok harus berupa angka bulat"
            ) from penyebab

        return cls(
            bagian[0],
            bagian[1],
            harga_modal,
            harga_jual,
            stok,
        )

    def tambah_stok(self, jumlah: int) -> None:
        """Menambahkan jumlah persediaan produk."""
        if jumlah <= 0:
            raise PenambahanStokTidakValidError(
                "jumlah penambahan stok harus positif"
            )
        self._stok += jumlah

    def kurangi_stok(self, jumlah: int) -> None:
        """Mengurangi jumlah persediaan produk."""
        if jumlah <= 0:
            raise PenguranganStokTidakValidError(
                "jumlah pengurangan stok harus positif"
            )
        if jumlah > self._stok:
            raise StokTidakMencukupiError(
                "stok tidak mencukupi untuk pengurangan"
            )
        self._stok -= jumlah

    def format_inventaris(self) -> str:
        """Menghasilkan ringkasan inventaris produk."""
        return (
            f"{self._kode} | {self._nama} | "
            f"Stok: {self._stok} | "
            f"Harga jual: {self._harga_jual:,}"
        )

    def keterangan(self) -> str:
        """Menghasilkan keterangan singkat produk."""
        return (
            f"{self._nama} dijual dengan harga "
            f"{self._harga_jual:,} dan tersedia "
            f"{self._stok} unit."
        )

    @contextmanager
    def transaksi(self) -> Iterator[Kios]:
        """Mengembalikan stok ke kondisi semula jika transaksi gagal."""
        stok_semula = self._stok
        try:
            yield self
        except Exception:
            self._stok = stok_semula
            raise


def _lempar_galat(galat: Exception) -> NoReturn:
    """Melempar kembali eksepsi untuk diterjemahkan."""
    raise galat


def terjemahkan_galat_kios(galat: Exception) -> str:  # noqa: PLR0911, PLR0912
    """Mengubah eksepsi menjadi pesan yang mudah dipahami pemilik kios."""
    try:
        _lempar_galat(galat)
    except StokTidakMencukupiError:
        return "Stok produk tidak mencukupi. Periksa persediaan terlebih dahulu."
    except PenambahanStokTidakValidError:
        return "Jumlah penambahan stok harus lebih dari nol."
    except PenguranganStokTidakValidError:
        return "Jumlah pengurangan stok harus lebih dari nol."
    except KodeProdukTidakValidError:
        return "Kode produk harus diisi dengan benar."
    except NamaProdukTidakValidError:
        return "Nama produk harus diisi."
    except HargaProdukTidakValidError:
        return "Periksa kembali harga modal dan harga jual produk."
    except StokAwalTidakValidError:
        return "Stok awal produk tidak boleh negatif."
    except BarisKiosTidakValidError:
        return "Format data produk salah. Periksa kembali isinya."
    except DataKiosTidakValidError:
        return "Data produk tidak valid. Silakan periksa kembali."
    except Exception:
        return "Terjadi kesalahan yang tidak dikenal."
