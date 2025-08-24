# Creation de vue pour le formulaire don
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import DonForm #pour importer le forme Don depuit le fichiers form.py
from .models import Don # pour importe le formulaire liste don
#IMPORTATTION DE FICHIR OPENPYXL pour téléchatger le ficher en excel
import openpyxl
from django.http import HttpResponse
from django.db.models import Sum
from .models import Don

def rapport_excel(request):
    # Création du fichier Excel
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Rapport Dons"

    # Entête
    ws.append(["Date", "Total Dîme CDF", "Total Dîme USD", "Total Offrande CDF", "Total Offrande USD", "Total Général CDF", "Total Général USD"])

    # Régrouper par date
    dons_par_jour = (
        Don.objects
        .values('DATE')
        .annotate(
            total_dime_fc=Sum('DIME_EN_FC'),
            total_dime_usd=Sum('DIME_EN_USD'),
            total_offrande_fc=Sum('OFFRA_EN_FC'),
            total_offrande_usd=Sum('OFFRA_EN_USD')
        )
        .order_by('DATE')
    )

    # Remplir le fichier Excel
    for don in dons_par_jour:
        ws.append([
    don['DATE'].strftime("%y-%m-%d"),
            don['total_dime_fc'] or 0,
            don['total_dime_usd'] or 0,
            don['total_offrande_fc'] or 0,
            don['total_offrande_usd'] or 0,
        ])

    # Réponse HTTP pour télécharger le fichier
    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response['Content-Disposition'] = 'attachment; filename="rapport_dons_par_jour.xlsx"'
    wb.save(response)
    return response
    def rapport (request):
        return HttpResponse("voici le rapport")
###############################################################################

#creation de vue pour le formulaire de liste don.html
def liste_dons(request):
    don= Don.objects.all().order_by('-DATE') #recupère le plus récent
    return render(request,'liste_dons.html',{'dons':dons})

#creation de vue pour le formulaire ajouter un don
def ajouter_don(request):
    if request.method == 'POST':
        form = DonForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Don enregistré avec succès.")
            return redirect('ajouter_don')
    else:
        form = DonForm()
    return render(request, 'ajouter_don.html', {'form': form})

