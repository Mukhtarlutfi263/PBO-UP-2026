# Refleksi Pertemuan 10

Pada pertemuan 10, saya mempelajari penggunaan exception khusus,
hierarki exception, dan mekanisme rollback pada transaksi.

Saya memahami bahwa exception khusus membantu membedakan kesalahan
data dengan pelanggaran aturan bisnis. Dengan hierarki exception,
penanganan kesalahan menjadi lebih terstruktur dan mudah dipahami.

Saya juga mempelajari bahwa context manager dapat digunakan untuk
menjaga konsistensi data. Jika transaksi mengalami kegagalan,
perubahan yang sudah dilakukan dapat dikembalikan ke kondisi semula.

Kesulitan yang saya alami adalah menentukan hierarki exception
yang tepat dan memastikan setiap kesalahan ditangani dengan jenis
exception yang sesuai. Saya mengatasinya dengan memeriksa kembali
kode dan menjalankan pengujian menggunakan pytest, mypy, dan Ruff.

Dari praktikum ini, saya belajar bahwa penanganan exception bukan
hanya untuk menghindari program berhenti, tetapi juga untuk menjaga
agar perilaku program tetap benar dan data tetap konsisten.
