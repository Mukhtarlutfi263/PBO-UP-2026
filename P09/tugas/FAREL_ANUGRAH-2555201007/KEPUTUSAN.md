# Keputusan Desain P09

## 1. Penggunaan Abstract Base Class (ABC)

Kelas `AlatTani` menggunakan `ABC` karena menjadi kelas induk untuk semua alat pertanian. Kelas ini tidak boleh dibuat menjadi objek secara langsung.

Metode `biaya_tambahan()` dan `syarat_pemakaian()` dibuat abstrak agar setiap jenis alat wajib memiliki implementasinya sendiri.

## 2. Pembagian Perhitungan Biaya Sewa

Perhitungan utama `biaya_sewa()` ditempatkan pada kelas `AlatTani` agar tidak terjadi pengulangan kode pada setiap subclass.

Setiap subclass hanya menyediakan perhitungan biaya tambahannya melalui `biaya_tambahan()`.

Khusus `Perontok`, metode `hari_ditagih()` digunakan untuk menerapkan ketentuan minimal dua hari penyewaan.

## 3. Penggunaan Protocol

`Sewaan` menggunakan `typing.Protocol` karena objek yang dapat disewakan tidak harus memiliki hubungan pewarisan dengan `AlatTani`.

`GerobakDorong` menjadi contoh penerapan duck typing. Kelas ini dapat digunakan oleh `DaftarHarga` selama menyediakan atribut dan metode yang sesuai dengan kontrak `Sewaan`.

## 4. Penggunaan Enum

`StatusSewa` menggunakan `Enum` agar status transaksi hanya dapat menggunakan pilihan yang sudah ditentukan, yaitu `DIPESAN`, `BERJALAN`, `SELESAI`, dan `BATAL`.

Metode `boleh_diubah()` menentukan apakah transaksi masih dapat menerima perubahan. Transaksi dengan status `SELESAI` atau `BATAL` tidak boleh ditambahkan alat lagi.

## 5. Pengujian

Pengujian dilakukan untuk memastikan kelas abstrak tidak dapat dibuat langsung, objek non-subclass dapat memenuhi Protocol, perhitungan biaya tetap benar, dan perubahan status transaksi mengikuti aturan yang ditentukan.
