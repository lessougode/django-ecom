import json

from django.http import JsonResponse
from django.shortcuts import render

# Create your views here.

from .models import *
from django.contrib.auth.decorators import login_required

from datetime import datetime




def Shop(request, *args, **kwargs):
    """ VUE DES PRODUITS"""
    template_name ='shop/index.html'
    
    # Récupérer tous les produits pour le catalogue
    produits = Produit.objects.all()


    #===================SI L'UTILISATEUR EST CONNECTER=====================================
    if request.user.is_authenticated:
       client = request.user.client
       commande, created = Commande.objects.get_or_create(client=client, complete=False)
       nombre_article = commande.get_panier_article

    else:
        articles = []
    
        commande = {
        'get_panier_article': 0,
        'get_panier_total': 0,
    }

        nombre_article = commande['get_panier_article']

    context = {
        
        'nombre_article':nombre_article,
        'produits':produits,
    
    }

    #==================================================================================
    # context ={
    #     'produits':produits
    # }

    return render(request, template_name, context)



def panier(request, *args, **kwargs):
    """ panier """
    templates_name = 'shop/panier.html'

   

    if request.user.is_authenticated:
        client = request.user.client
        commande, created = Commande.objects.get_or_create(client=client, complete=False)
        #articles = commande.commandearticle_set.all()
        articles = commande.commandearticle_set.filter(quantite__gt=0)
        nombre_article = commande.get_panier_article
    else:
        articles = []  # Pour un utilisateur non connecté, panier vide

        # Pour un utilisateur non connecté la commande est 0
        commande={
            'get_panier_total':0,
            'get_panier_article':0
        }

        nombre_article = commande['get_panier_article']
    

    context = {
        'articles':articles,
        'commande':commande,
        'nombre_article': nombre_article
    }
    return render(request, templates_name, context)



def commande(request, *args, **kwargs):
    """ Commande """
    templates_name = 'shop/commande.html'
    
    if request.user.is_authenticated:
       client = request.user.client
       commande, created = Commande.objects.get_or_create(client=client, complete=False)
       #articles = commande.commandearticle_set.all()
       articles = commande.commandearticle_set.filter(quantite__gt=0)
       nombre_article = commande.get_panier_article
    else:
        articles = []
    
        commande = {
        'get_panier_article': 0,
        'get_panier_total': 0
    }

        nombre_article = commande['get_panier_article']

    context = {
        'articles': articles,
        'commande': commande,
        'nombre_article':nombre_article,
    }
    return render(request, templates_name, context)




def update_article(request, *args, **kwargs):
    try:
        data = json.loads(request.body)
        produit_id = data['produit_id']
        action = data['action']
        
        # Vérification supplémentaire
        if not request.user.is_authenticated:
            return JsonResponse({
                "status": "error",
                "message": "Vous devez être connecté"
            }, status=401)
        
        if not hasattr(request.user, 'client'):
            return JsonResponse({
                "status": "error", 
                "message": "Profil client manquant"
            }, status=400)
        
        client = request.user.client
        produit = Produit.objects.get(id=produit_id)
        commande, created = Commande.objects.get_or_create(client=client, complete=False)
        
        commande_article = CommandeArticle.objects.filter(
            commande=commande,
            produit=produit
        ).first()
        
        if action == 'add':
            if commande_article:
                commande_article.quantite += 1
                commande_article.save()
            else:
                CommandeArticle.objects.create(
                    commande=commande,
                    produit=produit,
                    quantite=1
                )
        elif action == 'remove' and commande_article:
            commande_article.quantite -= 1
            if commande_article.quantite <= 0:
                commande_article.delete()
            else:
                commande_article.save()
        
        # Rafraîchir et retourner les valeurs à jour
        commande.refresh_from_db()
        
        return JsonResponse({
            "status": "success",
            "message": "Panier modifié",
            "nombre_article": commande.get_panier_article,
            "total": float(commande.get_panier_total)
        })
        
    except Produit.DoesNotExist:
        return JsonResponse({
            "status": "error",
            "message": "Produit non trouvé"
        }, status=404)
    except json.JSONDecodeError:
        return JsonResponse({
            "status": "error", 
            "message": "Données invalides"
        }, status=400)
    except Exception as e:
        return JsonResponse({
            "status": "error",
            "message": f"Erreur: {str(e)}"
        }, status=500)
    

def traitement_commande(request, *args, **kwargs):
  
    data = json.loads(request.body)
    transaction_id = datetime.now().timestamp    # recuperer le temps

    # vérifions si les données qui viennent sont pour un utilisateur connecté
    if request.user.is_authenticated:
        client = request.user.client
        commande, created = commande.objects.get_or_create(client=client, complete=False)

        total = float(data['form']['total'])
        #Vérifier que l'utilisateur ne modifie pas le code au frontend
        # Vérifions que le total que nous avons au frontend est conforme à celui du backend

        if commande.get_panier_total ==total:
            commande.complete =True
        
        commande.save()

        if commande.produit_physique:
            AddressChipping.objects.create(
                client=client,
                commande=commande,
                addresse=data['shipping']['addresse'],
                ville=data['shipping']['ville'],
                zipcode=data['shipping']['zipcode'],
            )
    else:
        print('Utilisateur non authentifié')


    return JsonResponse("Traitement complete!", safe=False)

