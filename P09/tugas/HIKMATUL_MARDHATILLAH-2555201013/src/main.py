"""Program utama simulasi penyewaan alat tani."""

from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def main() -> None:
    """Menampilkan simulasi biaya sewa berbagai alat tani."""
    daftar_alat = [
        Traktor("T01", "Traktor", 150_000, 10),
        PompaAir("P01", "Pompa Air", 75_000, 600),
        Perontok("R01", "Mesin Perontok", 200_000),
    ]

    lama_sewa = 3

    print("=== SIMULASI PENYEWAAN ALAT TANI ===")
    print(f"Lama sewa: {lama_sewa} hari\n")

    for alat in daftar_alat:
        print(alat)
        print(alat.keterangan())
        print(
            f"Biaya sewa {lama_sewa} hari: "
            f"{alat.biaya_sewa(lama_sewa):,}".replace(",", ".")
        )
        print("-" * 40)


if __name__ == "__main__":
    main()
