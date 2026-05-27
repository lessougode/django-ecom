# Pour la creation des utilisateurs
from django import forms

# Pour la creation des utilisateurs
from utilisateurs.models import Utilisateur

class UserForm(forms.ModelForm):
    class Meta:
        model =Utilisateur

        fields=[
            'nom_user',
            'prenoms_user',
            'matricule_user',
            'description_user'
        ]