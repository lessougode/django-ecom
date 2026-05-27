from django.db import models
from django.urls import reverse

# Create your models here.


class Utilisateur(models.Model):

    nom_user = models.CharField(
        max_length=100,
        default='',
        verbose_name='Nom:'
        )
    
    prenoms_user=models.CharField(
        max_length=100,
        default='',
        verbose_name='Prénoms:'
        )
    
    matricule_user=models.CharField(
        unique=True,
        default='',
        verbose_name='Matricule:'
        )
    
    description_user=models.TextField(
        blank=True,
        help_text='Votre texte',
        verbose_name='Description:')
    
    
    
#Redirection apres creation

def get_absolute_url(self):
    return reverse("utilisateurs:users_detail", kwargs={"pk": self.pk})
