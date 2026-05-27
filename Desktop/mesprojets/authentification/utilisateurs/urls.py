from django.urls import path

from .views import UtilisateurCreateView,UtilisateurListView,UtilisateurDetailView,UtilisateurUpdateView,UtilisateurDeleteView

app_name='utilisateurs'

urlpatterns = [

    path('create/',UtilisateurCreateView.as_view(), name='users_create'),

    path('list/',UtilisateurListView.as_view(), name='users_list'),

    path('detail/<int:pk>/',UtilisateurDetailView.as_view(), name='users_detail'),

    path('update/<int:pk>/',UtilisateurUpdateView.as_view(), name='users_update'),

    path('delete/<int:pk>/',UtilisateurDeleteView.as_view(), name='users_delete')
    
]