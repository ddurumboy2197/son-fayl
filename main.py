def teskari_tartib(fayl_ismi):
    try:
        with open(fayl_ismi, 'r') as f:
            qatorlar = f.readlines()
        qatorlar.reverse()
        with open(fayl_ismi, 'w') as f:
            f.writelines(qatorlar)
    except FileNotFoundError:
        print("Fayl topilmadi.")

teskari_tartib('fayl.txt')
