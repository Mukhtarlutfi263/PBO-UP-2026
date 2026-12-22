# Refleksi Praktikum P06

Pada praktikum P06, saya mempelajari penerapan konsep pewarisan (inheritance) dalam pemrograman berorientasi objek. Melalui kelas `AlatTani` sebagai kelas induk dan kelas `Traktor`, `PompaAir`, serta `Perontok` sebagai kelas turunan, saya memahami bahwa atribut dan method yang bersifat umum dapat diletakkan pada kelas induk, sedangkan perilaku khusus diterapkan pada masing-masing kelas turunan.

Saya juga mempelajari penggunaan `super()` untuk menjalankan konstruktor dan method milik kelas induk. Penggunaan `super()` membantu menghindari penulisan ulang kode yang sama dan memastikan validasi dari kelas induk tetap dijalankan oleh kelas turunan.

Selain itu, praktikum ini memberikan pemahaman tentang method khusus `__str__`, `__repr__`, `__eq__`, dan `__hash__`. Saya memahami bahwa `__str__` digunakan untuk menampilkan informasi objek secara mudah dibaca, sedangkan `__repr__` memberikan representasi objek untuk keperluan pengembangan dan debugging. Method `__eq__` dan `__hash__` perlu dibuat secara konsisten agar objek dapat dibandingkan dan digunakan sebagai anggota `set` atau kunci `dict`.

Kesulitan yang saya temui adalah memahami hubungan antara kelas induk dan kelas turunan, terutama ketika terjadi error karena atribut kelas induk belum diinisialisasi atau ketika method khusus belum diterapkan dengan benar. Saya mengatasinya dengan membaca pesan error, memeriksa kembali struktur kode, dan menjalankan pengujian menggunakan `pytest` serta pemeriksaan tipe dengan `mypy`.

Dari praktikum ini, saya menyimpulkan bahwa pewarisan dapat membuat kode lebih terstruktur dan mengurangi duplikasi, tetapi penggunaannya harus sesuai dengan hubungan antarobjek. Saya perlu terus berlatih agar lebih memahami kapan pewarisan tepat digunakan dan kapan komposisi menjadi pilihan yang lebih sesuai.