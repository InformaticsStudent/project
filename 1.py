class Karyawan:
  def __init__(self, nama, gaji, departemen):
    self.nama = nama #Properti 'nama'
    self.gaji = gaji
    self.departemen = departemen

  # Method untuk menampilkan informasi mahasiswa
  def display_info(self):
    print("Nama Karyawan:", self.nama)
    print("Gaji Karyawan:", self.gaji)
    print("Departemen:", self.departemen)

  # Membuat objek dari class 'Mahasiswa' dan memanggil methodnya
Karyawan = Karyawan("Efendi", "Rp. 25.000.000", "Pemasaran")
Karyawan.display_info()