# Refleksi Praktikum P09

Pada praktikum P09, saya mempelajari penggunaan Abstract Base Class (ABC), Protocol, dan Enum dalam pemrograman berorientasi objek menggunakan Python.

Dari praktikum ini, saya memahami bahwa ABC digunakan ketika beberapa class perlu mengikuti aturan yang sama melalui pewarisan. Class turunan harus mengimplementasikan method abstrak yang sudah ditentukan. Jika belum mengimplementasikannya, objek dari class tersebut tidak dapat dibuat. Sementara itu, Protocol digunakan untuk memeriksa kesesuaian suatu class berdasarkan method dan atribut yang dimilikinya, tanpa harus mewarisi Protocol tersebut secara langsung.

Saya juga mempelajari bahwa penggunaan Protocol perlu diperhatikan karena sebuah class bisa saja memenuhi bentuk kontrak secara tidak sengaja. Hal ini dapat menimbulkan kesalahan pemahaman, misalnya method dengan nama yang sama tetapi memiliki tujuan yang berbeda. Selain itu, Enum membantu membatasi nilai status agar pilihan status lebih teratur dan konsisten.

Pada bagian perhitungan biaya sewa, saya belajar bahwa proses perhitungan dapat dibuat lebih terstruktur dengan menempatkan aturan umum pada class induk dan menyesuaikan biaya tambahan pada class turunannya. Dengan begitu, setiap jenis alat dapat memiliki perhitungan yang sesuai tanpa harus mengulang seluruh proses.

Selama praktikum, saya memeriksa program menggunakan pemeriksa PBO, mypy, dan pytest. Hasil pemeriksaan menunjukkan bahwa kode berhasil melewati pemeriksa PBO, tidak memiliki masalah menurut mypy, dan seluruh 73 pengujian berhasil. Dari kegiatan ini, saya belajar bahwa program tidak cukup hanya bisa dijalankan, tetapi juga perlu diperiksa agar struktur dan perilakunya sesuai dengan ketentuan.

Kesulitan yang saya temui adalah memahami perbedaan antara ABC dan Protocol serta melihat dampak ketika suatu class memenuhi kontrak secara tidak sengaja. Setelah mencoba contoh program dan menjalankan pengujian, saya menjadi lebih memahami kapan masing-masing konsep digunakan.

Ke depannya, saya perlu lebih teliti dalam menentukan kontrak yang digunakan, memberi nama method sesuai fungsinya, dan menjalankan pemeriksaan setelah melakukan perubahan kode.
