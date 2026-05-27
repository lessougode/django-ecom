from django.shortcuts import render

# Create your views here.

# Classes BVIEWS

from django.urls import reverse
from django.views.generic import(
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView
)

from utilisateurs.form import UserForm
from utilisateurs.models import Utilisateur

class UtilisateurCreateView(CreateView):
    form_class=UserForm
    template_name='utilisateurs/users_create.html'
    queryset=Utilisateur.objects.all()
    success_url = '/list/'


class UtilisateurListView(ListView):
    template_name = 'utilisateurs/users_list.html'
    queryset = Utilisateur.objects.all()


class UtilisateurDetailView(DetailView):
    template_name = 'utilisateurs/users_detail.html'
    queryset = Utilisateur.objects.all()


class UtilisateurUpdateView(UpdateView):
    form_class=UserForm
    template_name = 'utilisateurs/users_update.html'
    queryset = Utilisateur.objects.all()
    success_url = '/list/'


class UtilisateurDeleteView(DeleteView):
    template_name = 'utilisateurs/users_delete.html'
    queryset = Utilisateur.objects.all()


    def get_success_url(self):
        return reverse('utilisateurs:users_list')