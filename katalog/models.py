from django.db import models


def delka_mmss_k7(sekundy):
    minuty, zbytek = divmod(sekundy, 60)
    return f"{minuty}:{zbytek:02d}"


class Hudebnik(models.Model):
    jmeno = models.CharField("Jméno", max_length=100)
    zanr = models.CharField("Žánr", max_length=50)
    rok_zalozeni = models.PositiveIntegerField("Rok založení")
    popis = models.TextField("Popis", blank=True)

    class Meta:
        ordering = ["jmeno"]

    def __str__(self):
        return self.jmeno


class Pisen(models.Model):
    nazev = models.CharField("Název", max_length=200)
    delka = models.PositiveIntegerField("Délka", help_text="v sekundách")
    rok_vydani = models.PositiveIntegerField("Rok vydání")
    hudebnik = models.ForeignKey(
        Hudebnik,
        on_delete=models.CASCADE,
        related_name="pisne",
    )

    class Meta:
        ordering = ["nazev"]

    def __str__(self):
        return self.nazev

    @property
    def delka_mmss(self):
        return delka_mmss_k7(self.delka)