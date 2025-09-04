# Terminal Calculator

Une calculatrice moderne en mode terminal utilisant les boîtes de dialogue natives du système.

![Screenshot](screenshot.png)

## 🚀 Fonctionnalités

- **Interface en mode terminal** : Utilise les boîtes de dialogue `dialog` natives
- **Calculs mathématiques avancés** : Opérateurs de base + fonctions scientifiques
- **Historique des calculs** : Sauvegarde et consultation de l'historique
- **Configuration personnalisable** : Précision, mode scientifique, thèmes
- **Mode calcul rapide** : Pour enchaîner plusieurs calculs
- **Compatible SSH** : Fonctionne parfaitement en connexion distante
- **Installation automatique** : Installe `dialog` si nécessaire

## 📋 Prérequis

- **Python 3.6+**
- **Système Linux/Unix** avec terminal
- **dialog** (installé automatiquement si manquant)

## 🔧 Installation

### Installation rapide

```bash
# Cloner le repository
git clone https://github.com/votre-username/terminal-calculator.git
cd terminal-calculator

# Rendre le script exécutable
chmod +x terminal-calculator.py

# Lancer la calculatrice
python3 terminal-calculator.py
```

### Installation système (optionnel)

```bash
# Copier dans /usr/local/bin pour utiliser partout
sudo cp terminal-calculator.py /usr/local/bin/tcalc
sudo chmod +x /usr/local/bin/tcalc

# Utiliser avec la commande 'tcalc'
tcalc
```

## 📖 Utilisation

### Démarrage

```bash
python3 terminal-calculator.py
```

### Fonctions disponibles

#### Opérateurs de base
- `+` Addition
- `-` Soustraction  
- `*` Multiplication
- `/` Division
- `**` Puissance
- `%` Modulo
- `()` Parenthèses

#### Fonctions mathématiques
- `sqrt(x)` - Racine carrée
- `abs(x)` - Valeur absolue
- `round(x)` - Arrondi
- `min(a,b)` - Minimum
- `max(a,b)` - Maximum

#### Fonctions scientifiques (mode scientifique)
- `sin(x)`, `cos(x)`, `tan(x)` - Fonctions trigonométriques
- `log(x)`, `exp(x)` - Logarithme et exponentielle
- `pi`, `e` - Constantes mathématiques

#### Variables spéciales
- `ans` - Dernier résultat calculé

### Exemples

```
2+3*4          → 14
sqrt(16)+3     → 7
2*pi           → 6.283185
ans*2          → (utilise le dernier résultat)
(2+3)**2       → 25
sin(pi/2)      → 1.0
```

## ⚙️ Configuration

La calculatrice propose plusieurs options de configuration :

- **Précision des résultats** : 0 à 15 décimales
- **Mode scientifique** : Active/désactive les fonctions avancées
- **Taille de l'historique** : Nombre de calculs à conserver
- **Navigation** : Raccourcis clavier et options d'affichage

## 🖥️ Compatibilité

### Systèmes supportés
- ✅ **Debian/Ubuntu** (apt)
- ✅ **RHEL/CentOS/Fedora** (yum/dnf)
- ✅ **Arch Linux** (pacman)
- ✅ **Connexions SSH** sans interface graphique
- ✅ **Serveurs headless**

### Versions Python testées
- ✅ Python 3.6+
- ✅ Python 3.8
- ✅ Python 3.10
- ✅ Python 3.11

## 🐛 Dépannage

### Dialog non trouvé
```bash
# Sur Debian/Ubuntu
sudo apt install dialog

# Sur RHEL/CentOS
sudo yum install dialog

# Sur Arch Linux
sudo pacman -S dialog
```

### Problèmes d'affichage
```bash
# Vérifier les variables d'environnement
echo $TERM
echo $LANG

# Réinitialiser le terminal
reset
```

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. **Fork** le projet
2. Créer une **branche** pour votre fonctionnalité (`git checkout -b feature/nouvelle-fonctionnalite`)
3. **Commit** vos changements (`git commit -am 'Ajout nouvelle fonctionnalité'`)
4. **Push** vers la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Ouvrir une **Pull Request**

## 📝 TODO

- [ ] Support des nombres complexes
- [ ] Graphiques ASCII pour les fonctions
- [ ] Export de l'historique en fichier
- [ ] Thèmes de couleurs personnalisés
- [ ] Support des unités de mesure
- [ ] Mode programmeur (binaire, hexadécimal)

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 👤 Auteur

**AlphaGo**
- GitHub: [@alphagoones](https://github.com/alphagoones)

## 🙏 Remerciements

- Merci à l'équipe **dialog** pour cet excellent outil
- Inspiré par les interfaces système classiques Unix/Linux
- Conçu pour les administrateurs système et développeurs

## ⭐ Support

Si ce projet vous aide, n'hésitez pas à lui donner une étoile ! ⭐
