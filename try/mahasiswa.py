from dataclasses import dataclass


@dataclass
class Mahasiswa:
    nim: str
    nama: str
    jurusan: str


class ManajemenMahasiswa:
    def __init__(self) -> None:
        self._data: dict[str, Mahasiswa] = {}

    def tambah_mahasiswa(self, nim: str, nama: str, jurusan: str) -> Mahasiswa:
        nim_bersih = nim.strip()
        if not nim_bersih:
            raise ValueError("NIM tidak boleh kosong.")
        if nim_bersih in self._data:
            raise ValueError(f"Mahasiswa dengan NIM {nim_bersih} sudah terdaftar.")

        mhs = Mahasiswa(
            nim=nim_bersih,
            nama=nama.strip(),
            jurusan=jurusan.strip(),
        )
        self._data[nim_bersih] = mhs
        return mhs

    def tampilkan_semua(self) -> list[Mahasiswa]:
        return list(self._data.values())



# Contoh penggunaan
sistem = ManajemenMahasiswa()
sistem.tambah_mahasiswa("2301001", "Rina", "Teknik Otomasi")
sistem.tambah_mahasiswa("2301002", "Budi", "Informatika")

for mhs in sistem.tampilkan_semua():
    print(f"{mhs.nim} - {mhs.nama} ({mhs.jurusan})")