# =====================
# ENTREPRISE
# =====================

class Company:
    def __init__(self, name):
        self.name = name
        self.argent = 80
        self.popularite = 60
        self.turn = 1
        self.marche = 40
        self.employes = 20
        # Liste d'effets différés : {"stat": str, "valeur": int, "apply_at": int}
        self.pending_effects = []

    def process_pending_effects(self):
        """Applique les effets qui arrivent à échéance au tour actuel."""
        applied_any = False
        for effect in self.pending_effects[:]: 
            if effect["apply_at"] == self.turn:
                current_val = getattr(self, effect["stat"])
                setattr(self, effect["stat"], current_val + effect["valeur"])
                print(f"  [CONSÉQUENCE PASSÉE] {effect['stat'].capitalize()} : {'+' if effect['valeur'] > 0 else ''}{effect['valeur']}")
                self.pending_effects.remove(effect)
                applied_any = True
        return applied_any

    def is_bankrupt(self):
        """Vérifie si une statistique critique est à 0 ou moins."""
        stats = {
            "Argent": self.argent,
            "Popularité": self.popularite,
            "Marché": self.marche,
            "Employés": self.employes
        }
        for name, value in stats.items():
            if value <= 0:
                return True, name
        return False, None