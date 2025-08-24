from django.contrib import admin
from .models import Membre, FonctionMembre, Categorie_Don, Don, Motif_Souscription, Souscription, Depences
# importation de méthode pour calcule le nombre des dons.
from django.db.models import Sum
from .models import Don,Membre,Categorie_Don,FonctionMembre,Motif_Souscription,Souscription,Depences #affiche les nombres des valeurs#
from.models import Don, Membre #permet de faiire appel de clé secondaier membre l'ors de l'ajout d'un don dynamiquement#
#chengement de l'affichage des tables dan l'interface admin avec le fichier CSS#

#importation des fichiers naissaire pour la creation d'un fichier excel 
from django.urls import path
from django.utils.html import format_html
from django.shortcuts import redirect
from .models import Don
from . import views
from django.contrib import admin

###############################################################################
@admin.register (Membre)
class MembreAdmin(admin.ModelAdmin ):
    list_display =('Numero','Noms','Sexe','Contact','Fonction')
    search_fields = ['Noms'] 

@admin.register (FonctionMembre)
class FonctionMembreAdmin(admin.ModelAdmin ):
    #list_display =('Libellé')
    search_fields = ['Libellé'] 

@admin.register (Categorie_Don)
class Categorie_DonAdmin(admin.ModelAdmin ):
    #list_display =('Libellé')
    search_fields = ['Libellé'] 

@admin.register (Don)
class DonAdmin(admin.ModelAdmin ):
    autocomplete_fields = ['MEMBRE'] #permet d'aficher un chant de recherche dynamique dun membre comme clé primaire dan l'jout d'un don#
    list_display =('NUMERO_RECU','MEMBRE','DIME_EN_USD','DIME_EN_FC','OFFRA_EN_USD','OFFRA_EN_FC','TOTAL_USD','TOTAL_FC','DATE','OSV')
    search_fields = ['MEMBRE__Noms'] 
    list_filter = ('MEMBRE','DATE')
##########################################
    changelist_template = 'admin/don_changelist.html'

    changelist_template = 'admin/don_changelist.html'

    def changelist_view(self, request, extra_context=None):
        # Récupérer le queryset actuel
        response = super().changelist_view(request, extra_context=extra_context)

        try:
            qs = response.context_data['cl'].queryset

            total_fc = qs.aggregate(Sum('DIME_EN_FC'))['DIME_EN_FC__sum'] or 0
            total_usd = qs.aggregate(Sum('DIME_EN_USD'))['DIME_EN_USD__sum'] or 0

            response.context_data['total_fc'] = total_fc
            response.context_data['total_usd'] = total_usd
        except (AttributeError, KeyError):
            pass

        return response
###############################################################################
#les codes pour la creation d'un bouton de tejechargement dans admin
    
    def voir_rapport(self,obj=None):                     #creation de lien voir rapport
        returnformat_html('<a hrref="/rapport_excel/">Voir rapport Excel</a')
        voir_rapport.short_description ="Rapport"
        changelist_template = "admin/don_changelist.html"
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('export-dons-par-jour/', self.admin_site.admin_view(views.rapport_excel), name='export_dons_par_jour'),
        ]
        return custom_urls + urls

    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context['export_link'] = format_html('<a class="button" href="export-dons-par-jour/">Exporter Dons par Jour (Excel)</a>')
        return super().changelist_view(request, extra_context=extra_context)

###########################################################################

@admin.register (Motif_Souscription) 
class Motif_SouscriptionAdmin(admin.ModelAdmin ):
    #list_display =('Designation')
    search_fields = ['Designation'] 

@admin.register (Souscription)
class SouscriptionAdmin(admin.ModelAdmin ):
    list_display =('MEMBRE','Designation','Montant','Date','Date_final','Dolard','Francs')
    search_fields = ['MEMBRE__Noms']  

@admin.register (Depences)
class DepencesAdmin(admin.ModelAdmin ):
    list_display =('Libellé','Montant','Dolard','Francs','Date','Description')
    search_fields = ['Libellé'] 