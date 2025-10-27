"""Permainan Rock, Paper, Scissors (Batu, Gunting, Kertas).

Program ini memungkinkan pengguna bermain melawan komputer dalam
permainan klasik batu, gunting, kertas. Pengguna memilih dengan
memasukkan teks, sementara komputer memilih secara acak. Hasilnya
akan ditentukan berdasarkan aturan standar permainan.
"""

from __future__ import annotations

import random
from typing import Dict, Iterable, Tuple

Choice = str
Outcome = str


CHOICES: Tuple[Choice, ...] = ("batu", "gunting", "kertas")
WIN_RULES: Dict[Choice, Choice] = {"batu": "gunting", "gunting": "kertas", "kertas": "batu"}

PROMPT = (
    "Pilih salah satu (batu/gunting/kertas) atau ketik 'keluar' untuk berhenti: "
)


def normalise_choice(raw_choice: str) -> Choice:
    """Normalisasi input pengguna menjadi huruf kecil tanpa spasi di sekitar."""
    return raw_choice.strip().lower()


def is_valid_choice(choice: Choice, valid_choices: Iterable[Choice]) -> bool:
    """Periksa apakah pilihan termasuk dalam pilihan yang diizinkan."""
    return choice in valid_choices


def determine_outcome(player: Choice, computer: Choice) -> Outcome:
    """Tentukan hasil permainan."""
    if player == computer:
        return "Seri!"
    if WIN_RULES[player] == computer:
        return "Kamu menang!"
    return "Komputer menang!"


def play_round(player_choice: Choice) -> Outcome:
    """Mainkan satu ronde dan kembalikan pesan hasil."""
    computer_choice = random.choice(CHOICES)
    outcome = determine_outcome(player_choice, computer_choice)
    print(f"Kamu memilih: {player_choice}")
    print(f"Komputer memilih: {computer_choice}")
    return outcome


def main() -> None:
    print("=== Selamat datang di permainan Batu, Gunting, Kertas! ===")
    while True:
        raw_choice = input(PROMPT)
        player_choice = normalise_choice(raw_choice)

        if player_choice in {"keluar", "exit", "quit"}:
            print("Terima kasih sudah bermain! Sampai jumpa.")
            break

        if not is_valid_choice(player_choice, CHOICES):
            print("Input tidak valid. Silakan masukkan batu, gunting, atau kertas.")
            continue

        result = play_round(player_choice)
        print(result)
        print("-")


if __name__ == "__main__":
    main()
