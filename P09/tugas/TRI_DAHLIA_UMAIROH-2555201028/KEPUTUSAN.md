# Keputusan Desain P09

## Pemilihan Abstract Base Class (ABC)

Saya menggunakan Abstract Base Class (ABC) pada kelas `AlatTani` karena Traktor, PompaAir, dan Perontok merupakan jenis alat tani yang memiliki hubungan pewarisan. Kelas `AlatTani` menyediakan atribut dan perilaku umum, termasuk perhitungan biaya sewa. Metode `biaya_tambahan()` dan `syarat_pemakaian()` dibuat abstrak agar setiap kelas turunan wajib memberikan implementasinya sendiri. Dengan demikian, kelas dasar tidak dapat dibuat menjadi objek secara langsung dan setiap alat memiliki perilaku khusus sesuai jenisnya.

## Pemilihan Protocol

Saya menggunakan `Protocol` pada `Sewaan` karena kontrak penyewaan tidak harus dipenuhi melalui pewarisan. Kelas `GerobakDorong` dapat memenuhi kontrak tersebut dengan menyediakan atribut `kode`, `nama`, serta metode `biaya_sewa()` dan `keterangan()`, tanpa harus mewarisi `AlatTani`. Pendekatan ini menerapkan structural typing sehingga kelas yang memiliki struktur sesuai dapat digunakan sebagai objek sewaan. Dengan demikian, sistem lebih fleksibel dan tidak bergantung pada satu hierarki pewarisan.