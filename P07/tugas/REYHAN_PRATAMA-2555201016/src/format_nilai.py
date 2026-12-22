
from functools import singledispatch


def _format_rupiah(nilai: int) -> str:
    return "Rp" + f"{nilai:,}".replace(",", ".")


@singledispatch
def format_nilai(nilai: object) -> str:
    return str(nilai)


@format_nilai.register
def _(nilai: int) -> str:
    return _format_rupiah(nilai)


@format_nilai.register
def _(nilai: bool) -> str:
    return str(nilai)


@format_nilai.register
def _(nilai: float) -> str:
    return f"{nilai:.1%}"


@format_nilai.register(list)
def _(nilai: list[int]) -> str:
    return ", ".join(_format_rupiah(item) for item in nilai)
