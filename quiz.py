import random 
import time
from questions import soal_quiz # import soal_quiz dari file questions.py

random.shuffle(soal_quiz) # ngacak urutan soal
skor = 0    # variabel buat nyimpen skor akhir

print("\nJAWAB SOAL DI BAWAH INI!")
for i in soal_quiz:
    print("\n" + i["pertanyaan"])   # show pertanyaan

    for opsi in i["opsi"]:  # loop buat nampilin opsi jawaban
        print(opsi) # show opsi jawaban

    jawaban = input("Jawaban: ").upper()    # input jawaban, terus diubah jadi uppercase

    if jawaban == i["jawaban"]: # cek jawaban, kalo benar
        print("Jawaban benar!")
        skor += 1   # tambah skor 1 kalo jawaban benar
    else:
        print("Yahh, salah!")

    time.sleep(1) # jeda 1 detik sebelum lanjut ke soal selanjutnya

print(f"\nSkor akhir: {(skor / len(soal_quiz)) * 100}") # hitung skor dalam persen