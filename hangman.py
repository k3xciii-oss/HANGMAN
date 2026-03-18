import random
import os

def clear():
    os.system('cls')

hangman = [
    """
     ------
     |    |
     |
     |
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |    |
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   /
     |
    --------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / \\
     |
    --------
    """
]

kata_list = kata_list = [
    "jakarta",
    "surabaya",
    "bandung",
    "medan",
    "semarang",
    "makassar",
    "yogyakarta",
    "denpasar",
    "palembang",
    "balikpapan"
]
kata = random.choice(kata_list) 

kata_tebak = ['_'] * len(kata)
huruf_dipilih = []
tebakan_salah = 0
maks_salah = len(hangman) - 1

while tebakan_salah < maks_salah:
    clear()
    print(hangman[tebakan_salah])
    print('Kata: ', ' '.join(kata_tebak))
    print('Huruf yang dipilih: ', ' '.join(huruf_dipilih))
    
    huruf = input('Masukkan satu huruf: ').lower()
    if len(huruf) != 1 or not huruf.isalpha():
        print('Masukkan satu huruf saja (a-z)!')
        input('Tekan enter untuk melanjutkan...')
        continue

    if huruf in huruf_dipilih:
        print('Huruf sudah digunakan')
        input('Tekan enter untuk melanjutkan...')
        continue

    if huruf in kata:
        for i in range(len(kata)):
            if kata[i] == huruf:
                kata_tebak[i] = huruf

    else:
        tebakan_salah += 1


    if '_' not in kata_tebak:
        print('Kata: ', ' '.join(kata_tebak))
        print('Selamat anda menang! Kata yang benar adalah:', kata)
        break
        

    if tebakan_salah >= maks_salah:
        clear()
        print(hangman[tebakan_salah])
        print('Maaf anda kalah!, Kata yang benar adalah:', kata)