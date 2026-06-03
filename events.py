import random

class Choice:
    def __init__(self, text, effect, conditions=None, long_term=None):
        self.text = text
        self.effect = effect 
        self.conditions = conditions or {}
        self.long_term = long_term or []

    def get_full_description(self):
        """Génère un texte explicatif complet avec les différents paramètres en français."""
        desc = f"{self.text}\n      Effet à court terme : "
        eff_list = [f"{k.capitalize()} {'+' if v > 0 else ''}{v}" for k, v in self.effect.items() if v != 0]
        desc += ", ".join(eff_list) if eff_list else "Aucun"
        
        if self.long_term:
            desc += "\n      Effet à long terme : "
            lt_list = [f"{stat.capitalize()} {'+' if val > 0 else ''}{val} (dans {delay} tours)" for stat, val, delay in self.long_term]
            desc += ", ".join(lt_list)
        return desc

    def available(self, company, total_turns):
        if "min_argent" in self.conditions and company.argent < self.conditions["min_argent"]:
            return False
        if self.long_term:
            max_delay = max([delay for stat, val, delay in self.long_term])
            if company.turn + max_delay > total_turns:
                return False
        return True

    def apply(self, company):
        for stat, val in self.effect.items():
            setattr(company, stat, getattr(company, stat) + val)

        for stat, valeur, delay in self.long_term:
            company.pending_effects.append({
                "stat": stat, "valeur": valeur, "apply_at": company.turn + delay
            })

class Event:
    def __init__(self, name, description, choices):
        self.name = name
        self.description = description
        self.choices = choices

def get_events():
    return [
        Event(
            "Baisse du pouvoir d'achat",
            "L'inflation grimpe et les clients font attention à leurs dépenses.",
            [
                Choice("Baisser les prix", {"argent": -10, "marche": +10}, long_term=[("popularite", +10, 2)]),
                Choice("Maintenir les marges", {"argent": +15, "marche": -10}),
                Choice("Lancer une gamme 'Eco'", {"argent": -20, "marche": +15}, long_term=[("argent", +30, 3)])
            ]
        ),
        Event(
            "Nouvelle taxe d'État",
            "Le gouvernement instaure une taxe sur les bénéfices imprévus.",
            [
                Choice("Payer sans broncher", {"argent": -25, "popularite": +10}),
                Choice("Optimisation fiscale agressive", {"argent": -5, "popularite": -20}, long_term=[("argent", +20, 2)]),
                Choice("Investir pour déduire", {"argent": -30, "marche": +10, "employes": +2})
            ]
        ),
        Event(
            "Demande client spécifique",
            "Un gros client demande une personnalisation complexe de vos produits.",
            [
                Choice("Accepter le défi", {"argent": -15, "employes": -3}, long_term=[("argent", +50, 3), ("marche", +10, 3)]),
                Choice("Sous-traiter la demande", {"argent": -5, "marche": +5}),
                Choice("Refuser le contrat", {"popularite": -5})
            ]
        ),
        Event(
            "Panne infrastructurelle",
            "Votre centre de données principal a subi une surtension.",
            [
                Choice("Tout remplacer (Neuf)", {"argent": -30, "marche": +5}),
                Choice("Réparer à l'économie", {"argent": -10}, long_term=[("marche", -10, 2)]),
                Choice("Passer sur le Cloud", {"argent": -20, "employes": -2}, long_term=[("marche", +15, 2)])
            ]
        ),
        Event(
            "Cyberattaque massive",
            "Des hackers ont bloqué vos serveurs et volé des données clients.",
            [
                Choice("Payer la rançon", {"argent": -40}, long_term=[("popularite", -15, 2)]),
                Choice("Recruter des experts", {"argent": -20, "employes": +2}, long_term=[("marche", +10, 3)]),
                Choice("Restaurer (lent)", {"marche": -15, "popularite": -20})
            ]
        ),
        Event(
            "Contrat Majeur",
            "Un client international souhaite un partenariat exclusif.",
            [
                Choice("Signer (Cash immédiat)", {"argent": +50, "marche": +5}, long_term=[("argent", -25, 3)]),
                Choice("Négocier (Durable)", {"argent": +20}, long_term=[("argent", +20, 2), ("argent", +20, 4)]),
                Choice("Refuser", {"popularite": +10})
            ]
        ),
        Event(
            "Grève des employés",
            "Votre équipe réclame la semaine de 4 jours.",
            [
                Choice("Accepter", {"argent": -15, "employes": +5}, long_term=[("popularite", +15, 2)]),
                Choice("Refuser", {"employes": -10, "popularite": -10}),
                Choice("Prime exceptionnelle", {"argent": -20, "popularite": +5})
            ]
        ),
        Event(
            "Opportunité d'Innovation",
            "Une start-up propose de vous vendre un brevet révolutionnaire.",
            [
                Choice("Acheter le brevet", {"argent": -40}, long_term=[("marche", +50, 4)]),
                Choice("Ignorer", {"marche": -5}),
                Choice("Espionnage industriel", {"argent": -10, "popularite": -30}, long_term=[("marche", +20, 2)])
            ]
        ),
        Event(
            "Subvention Publique",
            "L'État aide les entreprises qui recrutent des jeunes.",
            [
                Choice("Recruter 5 alternants", {"argent": +15, "employes": +5, "popularite": +5}),
                Choice("Ignorer", {})
            ]
        ),
        Event(
            "Scandale Écologique",
            "Une fuite de produit polluant est détectée.",
            [
                Choice("Nettoyer à fond", {"argent": -35, "popularite": +15}),
                Choice("Camoufler l'affaire", {"argent": -5, "popularite": -10}, long_term=[("popularite", -30, 3)]),
                Choice("Fermer le site", {"employes": -15, "marche": -10})
            ]
        ),
        Event(
            "Campagne Marketing Virale",
            "Une vidéo de vos bureaux devient un mème positif.",
            [
                Choice("Investir dans le buzz", {"argent": -10, "popularite": +25}),
                Choice("Vendre des produits dérivés", {"argent": +20, "popularite": +5}),
                Choice("Ne rien faire", {"popularite": +5})
            ]
        ),
        Event(
            "Audit de sécurité",
            "Les autorités contrôlent vos installations.",
            [
                Choice("Remise aux normes", {"argent": -20}, long_term=[("employes", +3, 1)]),
                Choice("Soudoyer l'auditeur", {"argent": -15, "popularite": -25}),
                Choice("Contester en justice", {"argent": -10}, long_term=[("argent", -10, 2)])
            ]
        )
    ]

def random_event():
    return random.choice(get_events())