# Keputusan Desain P09

## 1. Penggunaan Abstract Base Class (ABC)

Saya menggunakan `ABC` pada kelas `AlatTani` karena kelas tersebut menjadi dasar bagi alat pertanian. Metode `biaya_tambahan()` dan `syarat_pemakaian()` dibuat abstrak agar setiap kelas turunan wajib memiliki implementasinya sendiri.

## 2. Penggunaan Protocol

Saya menggunakan `Protocol` pada `Sewaan` agar objek yang memiliki atribut dan metode sesuai kontrak dapat digunakan oleh `DaftarHarga`, tanpa harus menjadi turunan kelas tertentu. Dengan demikian, `GerobakDorong` dapat digunakan meskipun tidak mewarisi `AlatTani`.

## 3. Batasan Protocol

`Protocol` hanya memeriksa kesesuaian bentuk dan perilaku yang didefinisikan. Protocol tidak menjamin bahwa makna atau tujuan metode suatu objek benar-benar sesuai dengan kebutuhan penyewaan.

## 4. Penggunaan Enum

Saya menggunakan `Enum` pada `StatusSewa` agar status transaksi memiliki pilihan yang tetap, yaitu `DIPESAN`, `BERJALAN`, `SELESAI`, dan `BATAL`. Metode `boleh_diubah()` digunakan untuk menentukan apakah transaksi masih dapat diubah.

## 5. Perlindungan Transaksi

Saya membatasi penambahan alat pada transaksi yang masih berstatus `DIPESAN` atau `BERJALAN`. Transaksi dengan status `SELESAI` atau `BATAL` tidak dapat ditambahkan alat lagi agar data transaksi tetap terjaga.