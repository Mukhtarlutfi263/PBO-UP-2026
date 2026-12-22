
from src.format_nilai import format_nilai
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def main() -> None:
    """Menjalankan demo polymorphism P07."""
    daftar_alat: list[AlatTani] = [
        Traktor("TR-01", "Traktor", 250_000, 25),
        PompaAir("PA-01", "Pompa Air", 100_000, 100),
        Perontok("PR-01", "Mesin Perontok", 150_000, 10),
    ]

    daftar_harga = DaftarHarga(daftar_alat)
    jumlah_hari = 2

    print("================================")
    print("   DEMO POLYMORPHISM P07")
    print("================================")
    print(f"Jumlah jenis alat: {daftar_harga.jumlah_alat}")
    print(f"Lama sewa: {jumlah_hari} hari")
    print("\nDAFTAR BIAYA SEWA")

    for nama, biaya in daftar_harga.biaya_semua(jumlah_hari):
        print(f"{nama}: {format_nilai(biaya)}")

    alat_termurah = daftar_harga.termurah(jumlah_hari)
    print(f"\nAlat termurah: {alat_termurah.nama}")
    print(
        "Total jika semua disewa: "
        f"{format_nilai(daftar_harga.total_bila_semua_disewa(jumlah_hari))}"
    )


if __name__ == "__main__":
    main()
