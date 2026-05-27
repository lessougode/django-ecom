var produitBtns = document.getElementsByClassName("update-panier");

for (var i = 0; i < produitBtns.length; i++) {
    produitBtns[i].addEventListener("click", function () {
        var produitId = this.dataset.produit;
        var action = this.dataset.action;

        if (user === "AnonymousUser") {
            window.location.href = "/login/";
        } else {
            updateUserCommande(produitId, action);
        }
    });
}

function updateUserCommande(produitId, action) {
    fetch("/update_article/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            'X-CSRFToken': csrftoken
        },
        body: JSON.stringify({ 
            produit_id: produitId, 
            action: action 
        }),
    })
    .then(response => response.json())
    .then(data => {
        console.log("Réponse:", data);
        if (data.status === 'success') {
            location.reload();
        } else {
            alert(data.message || "Erreur");
        }
    })
    .catch(error => {
        console.error("Erreur:", error);
        alert("Erreur de connexion");
    });
}
