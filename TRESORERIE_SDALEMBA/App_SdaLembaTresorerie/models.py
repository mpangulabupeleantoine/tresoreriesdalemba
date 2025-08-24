from django.db import models
class Membre (models.Model):
    Numero = models.CharField(max_length=20,primary_key=True)
    Noms = models.CharField(max_length=100)
    Sexe = models.CharField(max_length=10, choices=[('Masculin','Frère'),('Féminin','Soeur'),('P','Papa'),('M','Maman')])
    Contact = models.CharField(max_length=100,blank=True)
    Fonction = models.ForeignKey('FonctionMembre',on_delete=models.SET_NULL, null=True, blank=True)
    Adresse = models.CharField(max_length=10000)

    def __str__(self):return self.Noms

class FonctionMembre (models.Model):
    Libellé = models.CharField(max_length=100)

    def __str__(self):return self.Libellé

class Categorie_Don (models.Model):
    Libellé = models.CharField(max_length=100)
  
    def __str__(self):return self.Libellé

class Don (models.Model):
    NUMERO_RECU = models.CharField(max_length=10, blank=True,null=True,) #Blank=True signifie que: ce chant peut resté vide dans le formulaire, alors Null= Truue c'est dans la badd#
    MEMBRE = models.ForeignKey(Membre,on_delete=models.CASCADE)
    DIME_EN_USD = models.DecimalField(max_digits=10, decimal_places=1, null=True, blank=True)
    DIME_EN_FC = models.DecimalField(max_digits=10, decimal_places=0,blank=True, null=True,)
    OFFRA_EN_USD = models.DecimalField(max_digits=10, decimal_places=1, blank=True, null=True,)
    OFFRA_EN_FC = models.DecimalField(max_digits=10,decimal_places=0,null=True, blank=True, )
    TOTAL_USD = models.DecimalField(max_digits=10, decimal_places=1, blank=True,null=True,)
    TOTAL_FC = models.CharField(max_length=10, blank=True,null=True,)
    DATE = models.DateField() #Affiche le calandrier et le jour aujourdhui automatique#
    OSV = models.CharField(max_length=10, blank=True,null=True,)

    def __str__(self):return str(self.MEMBRE.Noms) # cet code permet que la clé secondaiire puis afficher le valeur#
    
    #calcul de la somme des dime en usd et en fc#
    def TOTAL_USD(self):
        return(self.DIME_EN_USD or 0)+(self.OFFRA_EN_USD or 0)
    
    def TOTAL_FC (self):
        return(self.DIME_EN_FC or 0)+(self.OFFRA_EN_FC or 0)

class Motif_Souscription (models.Model):
    Designation = models.CharField(max_length=100)

    def __str__(self):return self.Designation

class Souscription (models.Model):
    MEMBRE = models.ForeignKey(Membre,on_delete=models.CASCADE)
    Motif_Souscription = models.ForeignKey(Motif_Souscription,on_delete=models.CASCADE)
    Designation = models.CharField(max_length=100)
    Montant = models.DecimalField(max_digits=12,decimal_places=2)
    Date = models.DateField(auto_now_add=True)
    Date_final = models.DateField(auto_now_add=True)
    # le boolean nous affiche les case de choix
    Dolard = models.BooleanField(default=False)
    Francs = models.BooleanField(default=False)
    Contact = models.CharField(max_length=100,blank=True)
 
    def __str__(self):return f"{self.MEMBRE.Noms} - {self.Motif_Souscription.Designation} - {self.Montant}{self.Dolard}{self.Dolard}"

class Depences (models.Model):
    Libellé = models.CharField(max_length=255)
    Montant = models.DecimalField(max_digits=12,decimal_places=2)
    #les models boolean affiche le case à crocher comme choix
    Dolard = models.BooleanField(default=False)
    Francs = models.BooleanField(default=False)
    Date = models.DateField(auto_now_add=True)
    Description = models.TextField(blank=True)

    def __str__(self):return f"{self.Libellé} -  {self.Montant}{self.Dolard}{self.Francs}"



