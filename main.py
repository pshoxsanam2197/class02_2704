# 13-m
class Oyin:
    def __init__(self, nomi):
        self.nomi = nomi

    def boshlash(self):
        print("O'yin boshlandi")

class Shaxmat(Oyin):
    def boshlash(self):
        print("Shaxmat boshlandi")

ota = Oyin("Oyin")
ota.boshlash()

bola = Shaxmat("Shaxmat")
bola.boshlash()

# 14-m
class Bino:
    def __init__(self, manzil):
        self.manzil = manzil

    def info(self):
        print("Bino mavjud")

class Maktab (Bino):
    def info(self):
        print("Bu maktab")

ota = Bino("Bino")
ota.info()

bola = Maktab ("Maktab ")
bola.info()
