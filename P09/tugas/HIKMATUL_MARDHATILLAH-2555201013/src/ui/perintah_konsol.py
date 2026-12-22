"""Menangani perintah konsol menggunakan match."""

def jalankan_perintah(perintah: str) -> str:
    """Mengembalikan respons berdasarkan perintah."""
    match perintah.lower().strip():
        case "daftar":
            return "Menampilkan daftar alat."
        case "total":
            return "Menampilkan total biaya."
        case "keluar":
            return "Program selesai."
        case _:
            return "Perintah tidak dikenal."
