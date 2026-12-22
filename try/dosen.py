from dataclasses import dataclass


@dataclass
class Dosen:
    nidn: str
    nama: str
    keahlian: str
    jabatan_fungsional: str = "Asisten Ahli"


class ManajemenDosen:
    def __init__(self) -> None:
        self._data: dict[str, Dosen] = {}

    def tambah_dosen(
        self,
        nidn: str,
        nama: str,
        keahlian: str,
        jabatan_fungsional: str = "Asisten Ahli",
    ) -> Dosen:
        nidn_bersih = nidn.strip()
        if not nidn_bersih:
            raise ValueError("NIDN tidak boleh kosong.")
        if nidn_bersih in self._data:
            raise ValueError(f"Dosen dengan NIDN {nidn_bersih} sudah terdaftar.")

        dosen = Dosen(
            nidn=nidn_bersih,
            nama=nama.strip(),
            keahlian=keahlian.strip(),
            jabatan_fungsional=jabatan_fungsional.strip(),
        )
        self._data[nidn_bersih] = dosen
        return dosen

    def tampilkan_semua(self) -> list[Dosen]:
        return list(self._data.values())


# Contoh penggunaan
sistem_dosen = ManajemenDosen()
sistem_dosen.tambah_dosen("0715088501", "Dr. Andi Wijaya, M.T.", "Sistem Kendali", "Lektor")
sistem_dosen.tambah_dosen("0722049002", "Siti Aminah, S.Kom., M.Cs.", "Basis Data")
sistem_dosen.tambah_dosen("0781718718", "Dr. Abdullah Fiqru Siech S.Tr.T , M.Sc ", "Programming")

for dsn in sistem_dosen.tampilkan_semua():
    print(f"{dsn.nidn} - {dsn.nama} | {dsn.keahlian} ({dsn.jabatan_fungsional})")
