# Praktikum P06 – Pewarisan dan Method Khusus

Pada praktikum P06 ini, saya belajar membuat kelas turunan dari kelas `AlatTani`, yaitu `Traktor`, `PompaAir`, dan `Perontok`. Saya mencoba menggunakan `super()` agar kelas turunan tetap bisa menggunakan atribut dan method dari kelas induknya tanpa menulis ulang kode yang sama.

Saya juga belajar menimpa method `biaya_sewa()` sesuai kebutuhan setiap alat. Traktor memiliki tambahan biaya operator, PompaAir memiliki biaya solar, sedangkan Perontok menerapkan minimum sewa dua hari.

Selain itu, saya mempraktikkan penggunaan method khusus `__str__`, `__repr__`, `__eq__`, dan `__hash__`. Dari praktikum ini saya memahami cara menampilkan informasi objek, membandingkan dua objek berdasarkan kode alat, serta menggunakan objek sebagai anggota `set` dan kunci `dict`.

Saya juga mencoba menjalankan pengujian menggunakan `pytest`, pemeriksaan tipe dengan `mypy`, Ruff, dan pemeriksa PBO profil P06 untuk memastikan program berjalan sesuai ketentuan.