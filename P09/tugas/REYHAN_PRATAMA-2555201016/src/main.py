from src.format_nilai import format_nilai
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewaan import Sewaan
from src.model.traktor import Traktor


def main() -> None:
    """Menjalankan demo kontrak Sewaan P09."""
    daftar_alat: list[Sewaan] = [
        Traktor("TR-01", "Traktor", 150_000, 8),
        PompaAir("PA-01", "Pompa Air", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok", 200_000, 900),
    ]

    daftar_harga = DaftarHarga(daftar_alat)

    print("================================")
    print("   DEMO KONTRAK SEWAAN P09")
    print("================================")
    print(f"Jumlah jenis alat: {daftar_harga.jumlah_alat}")

    for jumlah_hari in (1, 3):
        print(f"\nDAFTAR BIAYA SEWA ({jumlah_hari} HARI)")
        for nama, biaya in daftar_harga.biaya_semua(jumlah_hari):
            print(f"{nama}: {format_nilai(biaya)}")


if __name__ == "__main__":
    main()