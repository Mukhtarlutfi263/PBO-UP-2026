# Praktikum P09 - Abstraksi

Pada praktikum P09 ini saya belajar mengubah kelas `AlatTani` menjadi kelas abstrak menggunakan `abc.ABC` dan `@abstractmethod`. Saya juga belajar memindahkan rumus biaya sewa ke kelas induk agar tidak perlu ditulis berulang pada setiap kelas turunan.

Selain itu, saya mencoba membuat `Protocol` sebagai kontrak agar kelas lain seperti `GerobakDorong` tetap bisa digunakan tanpa harus mewarisi `AlatTani`. Saya juga belajar menggunakan `Enum` untuk membatasi status penyewaan seperti dipesan, berjalan, selesai, dan batal.

Dari praktikum ini saya belajar memperbaiki pengujian setelah perubahan kelas, serta memastikan program tetap menghasilkan perhitungan biaya sewa yang sama seperti sebelumnya. Saya juga melakukan pengecekan menggunakan pytest, mypy, dan periksa_pbo.py.