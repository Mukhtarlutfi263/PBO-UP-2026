"""Program utama demonstrasi PBO pertemuan 9."""

from src.format_nilai import sebagai_teks
from src.model.alat_tani import AlatTani
from src.model.alamat import Alamat
from src.model.daftar_harga import DaftarHarga
from src.model.gerobak_dorong import GerobakDorong
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewaan import Sewaan
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor
from src.model.penyewa import Penyewa
from src.ui.perintah_konsol import PerintahKonsol


def main() -> None:
    alat: list[AlatTani] = [
        Traktor("TR-01", "Traktor Roda Dua Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 200_000, 900),
    ]

    print("=== DEMONSTRASI KELAS ABSTRAK DAN POLIMORFISME ===")
    for item in alat:
        print(item)
        print(
            f"    1 hari: {AlatTani.format_rupiah(item.biaya_sewa(1))}  "
            f"3 hari: {AlatTani.format_rupiah(item.biaya_sewa(3))}"
        )

    print("\n=== DEMONSTRASI PROTOCOL SEWAAN ===")
    gerobak = GerobakDorong(50_000)
    print("Nama:", gerobak.nama)
    print("Keterangan:", gerobak.keterangan())
    print("Biaya 3 hari:", AlatTani.format_rupiah(gerobak.biaya_sewa(3)))
    print("Memenuhi Protocol Sewaan:", isinstance(gerobak, Sewaan))
    print("Termasuk AlatTani:", isinstance(gerobak, AlatTani))

    print("\n=== DAFTAR HARGA ===")
    daftar = DaftarHarga([*alat, gerobak])
    print(daftar.tabel(3))
    print(
        "Total semua alat:",
        AlatTani.format_rupiah(daftar.total_bila_semua_disewa(3)),
    )

    print("\n=== PERINTAH KONSOL ===")
    konsol = PerintahKonsol(DaftarHarga(alat), alat)
    for perintah in [
        "bantuan",
        "harga TR-01 3",
        "termurah 3",
        "harga XX-99 1",
    ]:
        print(f"> {perintah}")
        print(konsol.jalankan(perintah))

    print("\n=== DEMONSTRASI ENUM STATUS SEWA ===")
    penyewa = Penyewa(
        "Budi",
        "1234567890123456",
        Alamat("Melati", "Sukamaju", "Bangkinang"),
        "081234567890",
    )

    transaksi = Sewa("SW-P09-01", penyewa)

    print("Status awal:", transaksi.status.value)

    transaksi.ubah_status(StatusSewa.BERJALAN)
    print("Status setelah diubah:", transaksi.status.value)

    transaksi.ubah_status(StatusSewa.SELESAI)
    print("Status akhir:", transaksi.status.value)

    print("\n=== SINGLEDISPATCH ===")
    print("Bilangan bulat:", sebagai_teks(150_000))
    print("Bilangan pecahan:", sebagai_teks(0.25))
    print("Daftar nilai:", sebagai_teks([10_000, "Traktor", 0.5]))


if __name__ == "__main__":
    main()
