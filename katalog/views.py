from django.shortcuts import render

# Create your views here.
from django.contrib import messages
from django.db.models import Count, Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import HudebnikForm, PisenForm
from .models import Hudebnik, Pisen, delka_mmss_k7



def hudebnik_seznam(request):
    hledat = request.GET.get("q", "").strip()
    zanr = request.GET.get("zanr", "").strip()

    hudebnici = Hudebnik.objects.annotate(pocet_pisni=Count("pisne"))
    if hledat:
        hudebnici = hudebnici.filter(jmeno__icontains=hledat)
    if zanr:
        hudebnici = hudebnici.filter(zanr=zanr)

    zanry = Hudebnik.objects.order_by("zanr").values_list("zanr", flat=True).distinct()

    return render(request, "katalog/hudebnik_seznam.html", {
        "hudebnici": hudebnici,
        "hledat": hledat,
        "zanr": zanr,
        "zanry": zanry,
    })


def hudebnik_detail(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    soucet = hudebnik.pisne.aggregate(soucet=Sum("delka"))["soucet"] or 0
    return render(request, "katalog/hudebnik_detail.html", {
        "hudebnik": hudebnik,
        "celkova_delka": delka_mmss_k7(soucet),
    })


def hudebnik_novy(request):
    if request.method == "POST":
        form = HudebnikForm(request.POST)
        if form.is_valid():
            hudebnik = form.save()
            messages.success(request, "Hudebník byl uložen.")
            return redirect("hudebnik_detail", pk=hudebnik.pk)
    else:
        form = HudebnikForm()
    return render(request, "katalog/hudebnik_form.html", {
        "form": form,
        "nadpis": "Přidat hudebníka",
    })


def hudebnik_upravit(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    if request.method == "POST":
        form = HudebnikForm(request.POST, instance=hudebnik)
        if form.is_valid():
            form.save()
            messages.success(request, "Hudebník byl uložen.")               # BONUS
            return redirect("hudebnik_detail", pk=hudebnik.pk)
    else:
        form = HudebnikForm(instance=hudebnik)
    return render(request, "katalog/hudebnik_form.html", {
        "form": form,
        "hudebnik": hudebnik,
        "nadpis": f"Upravit hudebníka – {hudebnik.jmeno}",
    })


def hudebnik_smazat(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    if request.method == "POST":
        jmeno = hudebnik.jmeno
        hudebnik.delete()
        messages.success(request, f"Hudebník {jmeno} byl smazán.")          # BONUS
        return redirect("hudebnik_seznam")
    return render(request, "katalog/hudebnik_smazat.html", {"hudebnik": hudebnik})



def pisen_nova(request, hudebnik_id):
    hudebnik = get_object_or_404(Hudebnik, pk=hudebnik_id)
    if request.method == "POST":
        form = PisenForm(request.POST)
        if form.is_valid():
            pisen = form.save(commit=False)
            pisen.hudebnik = hudebnik
            pisen.save()
            messages.success(request, "Píseň byla uložena.")                # BONUS
            return redirect("hudebnik_detail", pk=hudebnik.pk)
    else:
        form = PisenForm()
    return render(request, "katalog/pisen_form.html", {
        "form": form,
        "hudebnik": hudebnik,
        "nadpis": f"Nová píseň – {hudebnik.jmeno}",
    })


def pisen_upravit(request, hudebnik_id, pk):
    pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
    if request.method == "POST":
        form = PisenForm(request.POST, instance=pisen)
        if form.is_valid():
            form.save()
            messages.success(request, "Píseň byla uložena.")                # BONUS
            return redirect("hudebnik_detail", pk=hudebnik_id)
    else:
        form = PisenForm(instance=pisen)
    return render(request, "katalog/pisen_form.html", {
        "form": form,
        "hudebnik": pisen.hudebnik,
        "nadpis": f"Upravit píseň – {pisen.hudebnik.jmeno}",
    })


def pisen_smazat(request, hudebnik_id, pk):
    pisen = get_object_or_404(Pisen, pk=pk, hudebnik_id=hudebnik_id)
    if request.method == "POST":
        pisen.delete()
        messages.success(request, "Píseň byla smazána.")                    # BONUS
        return redirect("hudebnik_detail", pk=hudebnik_id)
    return render(request, "katalog/pisen_smazat.html", {"pisen": pisen})