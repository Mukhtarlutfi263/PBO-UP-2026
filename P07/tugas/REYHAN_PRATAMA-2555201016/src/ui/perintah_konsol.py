
def terjemahkan_perintah(perintah: str) -> str:
    """Mengubah input pengguna menjadi perintah yang dikenali."""
    bagian = perintah.strip().lower().split()

    match bagian:
        case ["rekap"]:
            hasil = "rekap"
        case ["tertinggi"]:
            hasil = "tertinggi"
        case ["terendah"]:
            hasil = "terendah"
        case ["total"]:
            hasil = "total"
        case ["bantuan"]:
            hasil = "bantuan"
        case ["pegawai", nama] if nama:
            hasil = f"pegawai:{nama}"
        case []:
            hasil = "kosong"
        case [_, *_]:
            hasil = "tidak_dikenal"

    return hasil
