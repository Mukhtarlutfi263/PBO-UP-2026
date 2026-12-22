"""Pemformatan nilai berdasarkan tipe menggunakan singledispatch."""

from functools import singledispatch


@singledispatch
def format_nilai(nilai: object) -> str:
    """Memformat nilai umum."""
    return str(nilai)


@format_nilai.register
def _(nilai: bool) -> str:
    """Memformat nilai boolean."""
    return str(nilai)


@format_nilai.register
def _(nilai: int) -> str:
    """Memformat bilangan bulat."""
    return f"{nilai:,}".replace(",", ".")


@format_nilai.register
def _(nilai: float) -> str:
    """Memformat bilangan desimal."""
    return f"{nilai:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


@format_nilai.register
def _(nilai: str) -> str:
    """Memformat teks."""
    return nilai
