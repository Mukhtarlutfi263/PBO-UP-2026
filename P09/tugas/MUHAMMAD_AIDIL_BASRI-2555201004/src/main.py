
"""Menjalankan aplikasi SIPALA dari terminal."""

from src.model.alamat import Alamat
from src.model.daftar_harga import DaftarHarga
from src.model.penyewa import Penyewa
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewaan import Sewaan
from src.model.traktor import Traktor


def main() -> None:
    """Menampilkan contoh penggunaan aplikasi SIPALA."""
    alamat = Alamat("Pulau Jambu", "Kuok", "Kampar")
    penyewa = Penyewa("1406012509900001", "Budi Santoso", alamat)

    print("=== SISTEM INFORMASI PENYEWAAN ALAT PERTANIAN ===")
    print(f"Penyewa: {penyewa.identitas()}")
    print(f"Alamat: {alamat.kelurahan}, {alamat.kota}")

    alat_sewaan: list[Sewaan] = [
        Traktor("TR-01", "Traktor Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok", 200_000, 900),
    ]

    daftar = DaftarHarga(alat_sewaan)

    print()
    print(daftar.tabel(1))

    print()
    print(daftar.tabel(3))

    print()
    termurah = daftar.termurah(1)
    print(
        f"Alat dengan biaya termurah: "
        f"{termurah.nama} ({termurah.kode})"
    )


if __name__ == "__main__":
    main()
