from dataclasses import dataclass


@dataclass
class Staf:
    nip: str
    nama: str
    unit_kerja: str
    jabatan: str = "Staf Administrasi"


class ManajemenStaf:
    def __init__(self) -> None:
        self._data: dict[str, Staf] = {}

    def tambah_staf(
        self,
        nip: str,
        nama: str,
        unit_kerja: str,
        jabatan: str = "Staf Administrasi",
    ) -> Staf:
        nip_bersih = nip.strip()
        if not nip_bersih:
            raise ValueError("NIP/ID Staf tidak boleh kosong.")
        if nip_bersih in self._data:
            raise ValueError(f"Staf dengan NIP {nip_bersih} sudah terdaftar.")

        staf = Staf(
            nip=nip_bersih,
            nama=nama.strip(),
            unit_kerja=unit_kerja.strip(),
            jabatan=jabatan.strip(),
        )
        self._data[nip_bersih] = staf
        return staf

    def tampilkan_semua(self) -> list[Staf]:
        return list(self._data.values())


# Contoh penggunaan
sistem_staf = ManajemenStaf()
sistem_staf.tambah_staf("199204152019031004", "Bambang Sutrisno", "BAAK", "Kepala Subbagian")
sistem_staf.tambah_staf("199508212020122009", "Dewi Lestari", "Keuangan")

for stf in sistem_staf.tampilkan_semua():
    print(f"{stf.nip} - {stf.nama} | {stf.unit_kerja} ({stf.jabatan})")
