class Karyawan:
  def __init__(self, nama, gaji, departemen):
        self.nama = nama
        self.gaji = gaji
        self.departemen = departemen

  def display_info(self):
    print("Nama Karyawan:", self.nama)
    print("Gaji:", self.gaji)
    print("Departemen:", self.departemen)

# MEMBUAT OBJEK CLASS Karyawan
Karyawan = Karyawan("Riki Efendi", "Rp. 25 juta", "Keuangan")
Karyawan.display_info()