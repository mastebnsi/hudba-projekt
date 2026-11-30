from datetime import date

from django import forms

from .models import Hudebnik, Pisen


class HudebnikForm(forms.ModelForm):
    class Meta:
        model = Hudebnik
        fields = ["jmeno", "zanr", "rok_zalozeni", "popis"]


class PisenForm(forms.ModelForm):
    class Meta:
        model = Pisen
        fields = ["nazev", "delka", "rok_vydani"]

    def clean_delka(self):
        delka = self.cleaned_data["delka"]
        if delka <= 0:
            raise forms.ValidationError("Délka musí být kladné číslo.")
        return delka

    def clean_rok_vydani(self):
        rok = self.cleaned_data["rok_vydani"]
        if rok > date.today().year:
            raise forms.ValidationError("Rok vydání nesmí být v budoucnosti.")
        return rok