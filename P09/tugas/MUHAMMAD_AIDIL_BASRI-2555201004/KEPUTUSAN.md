# KEPUTUSAN PERANCANGAN P09

**Proyek:** SIPALA — Sistem Informasi Penyewaan Alat Pertanian  
**Pertemuan:** P09 — Kelas Abstrak, Kontrak Struktural, dan Enum

## 1. Pemilihan Kelas Abstrak (`abc.ABC`)

Pada proyek SIPALA, `AlatTani` dijadikan kelas abstrak dengan menggunakan `abc.ABC`. Kelas ini menjadi dasar bagi jenis alat pertanian seperti `Traktor`, `PompaAir`, dan `Perontok`, sehingga tidak dimaksudkan untuk dibuat menjadi objek secara langsung.

Method `biaya_tambahan()` dan `syarat_pemakaian()` ditetapkan sebagai method abstrak menggunakan `@abstractmethod`. Setiap kelas turunan wajib menyediakan implementasi kedua method tersebut. ABC dipilih karena jenis-jenis alat tersebut merupakan satu keluarga objek yang memiliki karakteristik dan aturan dasar yang sama. Dengan demikian, kelalaian mengimplementasikan method wajib dapat diketahui ketika objek kelas turunan dibuat.

## 2. Pemilihan Kontrak Struktural (`typing.Protocol`)

Pada proyek SIPALA, `Sewaan` menggunakan `typing.Protocol` sebagai kontrak struktural. `DaftarHarga` membutuhkan objek yang menyediakan atribut dan method sesuai kontrak, seperti `kode`, `nama`, `biaya_sewa()`, dan `keterangan()`.

Protocol dipilih agar kebutuhan tersebut tidak membatasi objek hanya pada kelas yang mewarisi `AlatTani`. Kelas lain yang tidak berada dalam keluarga pewarisan yang sama tetap dapat digunakan apabila menyediakan struktur dan tipe anggota yang sesuai. Pendekatan ini membuat komponen daftar harga lebih fleksibel dan tidak terlalu bergantung pada satu hierarki kelas.

Namun, kesesuaian struktur tidak selalu menjamin kesesuaian makna. Karena itu, objek yang dimasukkan ke daftar harga tetap harus benar-benar merepresentasikan sesuatu yang dapat disewakan.

## 3. Pemilihan `Enum` untuk Status Transaksi

Pada proyek SIPALA, `StatusSewa` menggunakan `Enum` untuk membatasi status transaksi pada pilihan yang telah ditentukan, yaitu `DIPESAN`, `BERJALAN`, `SELESAI`, dan `BATAL`.

Penggunaan Enum menghindari kesalahan penulisan yang mungkin terjadi apabila status disimpan sebagai teks biasa, misalnya `"seleai"`. Status juga tidak lagi diwakili oleh sembarang teks, sehingga nilai yang digunakan lebih konsisten. Method `boleh_diubah()` membantu menentukan apakah transaksi masih dapat diubah berdasarkan statusnya.

## 4. Kesimpulan

ABC, Protocol, dan Enum digunakan untuk kebutuhan yang berbeda dan saling melengkapi. ABC menetapkan aturan wajib bagi kelas-kelas dalam satu keluarga pewarisan. Protocol menetapkan kemampuan yang harus dimiliki suatu objek tanpa mewajibkan hubungan pewarisan tertentu. Enum membatasi nilai status transaksi agar konsisten. Penerapan ketiganya membantu membuat rancangan SIPALA lebih terstruktur, fleksibel, dan mudah diperiksa.
