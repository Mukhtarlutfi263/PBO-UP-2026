"""Penerjemah perintah konsol untuk praktikum P07."""


def terjemahkan_perintah(perintah: str) -> tuple[str, ...]:
    """Menerjemahkan teks perintah menjadi instruksi."""
    bagian = perintah.strip().lower().split()
    hasil: tuple[str, ...]

    match bagian:
        case []:
            hasil = ("kosong",)

        case ["bantuan"] | ["?"]:
            hasil = ("bantuan",)

        case [aksi, hari] if (
            aksi in ("daftar", "tertinggi", "terendah", "total", "termurah")
            and hari.isdigit()
            and int(hari) > 0
        ):
            hasil = (aksi, hari)

        case ["harga", kode, hari] if kode and hari.isdigit() and int(hari) > 0:
            hasil = ("harga", kode.upper(), hari)

        case ["daftar", *_] | ["harga", *_] | ["termurah", *_]:
            hasil = ("perintah_tidak_valid",)

        case [_, *_]:
            hasil = ("tidak_dikenal",)

    return hasil
