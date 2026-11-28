import turtle

class Sekil:
    def __init__(self, kenar_sayisi_gelen, kenar_uzunlugu_gelen, renk_gelen):
        self.ks = kenar_sayisi_gelen
        self.ku = kenar_uzunlugu_gelen
        self.renk = renk_gelen
    
    def ciz(self):
        for a in range(self.ks):
            turtle.forward(self.ku)
            turtle.right(360/self.ks)

    def __str__(self):
        return f"Kenar sayısı: {self.ks}, Kenar uzunlugu: {self.ku}"

sekil1 = Sekil(5, 100, "red")

print(sekil1)
print(type(sekil1))

sekil1.ciz()

sekil2 = Sekil(6, 100, "red")
sekil2.ciz()

turtle.done()