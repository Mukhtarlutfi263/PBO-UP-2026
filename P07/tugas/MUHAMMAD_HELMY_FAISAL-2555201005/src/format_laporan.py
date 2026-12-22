from functools import singledispatch


@singledispatch
def format_nilai(nilai: object) -> str:
    """Pemformat umum untuk tipe yang tidak memiliki penanganan khusus."""
    return str(nilai)


@format_nilai.register(int)
def _format_bulat(nilai: int) -> str:
    return "Rp" + f"{nilai:,}".replace(",", ".")


@format_nilai.register(float)
def _format_pecahan(nilai: float) -> str:
    return f"{nilai * 100:.1f}%"


@format_nilai.register(list)
def _format_daftar(nilai: list[object]) -> str:
    return ", ".join(format_nilai(butir) for butir in nilai)