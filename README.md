### Kendala API
API Fastprint menggunakan autentikasi berbasis session, cookies,
serta username dinamis dari server sehingga tidak selalu dapat diakses
secara konsisten.

Sebagai solusi, sistem tetap mencoba mengambil data dari API asli.
Jika gagal, digunakan dummy data dengan struktur yang menyerupai
response API untuk memastikan fitur CRUD dan database tetap dapat diuji.
