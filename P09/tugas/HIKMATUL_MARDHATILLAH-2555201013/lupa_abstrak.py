from src.model.alat_tani import AlatTani


class Penggiling(AlatTani):
    """Jenis alat yang lupa memenuhi satu method abstrak."""

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        return 50_000


alat = Penggiling("PG-01", "Penggiling", 120_000)
