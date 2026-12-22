from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Generic, TypeVar


@dataclass
class Orang(ABC):
    """Base class: semua entitas punya id unik dan nama."""
    id: str
    nama: str

    LABEL_ID = "ID"  # dioverride di subclass (NIM/NIDN/NIP)

    @abstractmethod
    def deskripsi(self) -> str: ...

    def __str__(self) -> str:
        return f"{self.id} - {self.nama} | {self.deskripsi()}"


@dataclass
class Mahasiswa(Orang):
    jurusan: str = ""
    LABEL_ID = "NIM"

    def deskripsi(self) -> str:
        return self.jurusan


@dataclass
class Dosen(Orang):
    keahlian: str = ""
    jabatan_fungsional: str = "Asisten Ahli"
    LABEL_ID = "NIDN"

    def deskripsi(self) -> str:
        return f"{self.keahlian} ({self.jabatan_fungsional})"


@dataclass
class Staf(Orang):
    unit_kerja: str = ""
    jabatan: str = "Staf Administrasi"
    LABEL_ID = "NIP"

    def deskripsi(self) -> str:
        return f"{self.unit_kerja} ({self.jabatan})"


T = TypeVar("T", bound=Orang)


class Manajemen(Generic[T]):
    """Satu class manajemen untuk semua tipe Orang."""

    def __init__(self, tipe: type[T]) -> None:
        self._tipe = tipe
        self._data: dict[str, T] = {}

    def tambah(self, id: str, nama: str, **atribut: str) -> T:
        label = self._tipe.LABEL_ID
        id_bersih = id.strip()
        if not id_bersih:
            raise ValueError(f"{label} tidak boleh kosong.")
        if id_bersih in self._data:
            raise ValueError(
                f"{self._tipe.__name__} dengan {label} {id_bersih} sudah terdaftar."
            )
        atribut_bersih = {k: v.strip() for k, v in atribut.items()}
        obj = self._tipe(id=id_bersih, nama=nama.strip(), **atribut_bersih)
        self._data[id_bersih] = obj
        return obj

    def tampilkan_semua(self) -> list[T]:
        return list(self._data.values())


if __name__ == "__main__":
    mahasiswa = Manajemen(Mahasiswa)
    mahasiswa.tambah("2301001", "Rina", jurusan="Teknik Otomasi")
    mahasiswa.tambah("2301002", "Budi", jurusan="Informatika")

    dosen = Manajemen(Dosen)
    dosen.tambah("0715088501", "Dr. Andi Wijaya, M.T.", keahlian="Sistem Kendali",
                 jabatan_fungsional="Lektor")
    dosen.tambah("0722049002", "Siti Aminah, S.Kom., M.Cs.", keahlian="Basis Data")

    staf = Manajemen(Staf)
    staf.tambah("199204152019031004", "Bambang Sutrisno", unit_kerja="BAAK",
                jabatan="Kepala Subbagian")
    staf.tambah("199508212020122009", "Dewi Lestari", unit_kerja="Keuangan")

    for sistem in (mahasiswa, dosen, staf):
        for orang in sistem.tampilkan_semua():
            print(orang)