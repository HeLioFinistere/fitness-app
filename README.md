# Full Body Fitness - Programme de Remise en Forme 🏋️

## 📋 Description

Application Python avec interface Tkinter pour un **programme complet de remise en forme** avec chaise romaine.

**Caractéristiques principales:**
- ✅ **3 séances par semaine** (Lundi, Mercredi, Vendredi)
- ✅ **Série unique** par groupe musculaire
- ✅ **3 niveaux de difficulté** (Débutant, Intermédiaire, Avancé)
- ✅ **Calcul automatique IMC** avec catégories colorées
- ✅ **Exercices détaillés** avec étapes et conseils
- ✅ **Minuteur de repos** (30s, 1min, 1min30)
- ✅ **Aide élastique** configurable en kg
- ✅ **Export ODS** de l'historique des séances

---

## 🚀 Installation

### Prérequis
- Python 3.7+
- pip

### Étapes

1. **Clonez le repository**
```bash
git clone https://github.com/HeLioFinistere/fitness-app.git
cd fitness-app
```

2. **Installez les dépendances**
```bash
pip install -r requirements.txt
```

3. **Lancez l'application**
```bash
python main.py
```

---

## 📖 Utilisation

### 1️⃣ Créer votre Profil
- Cliquez sur **"Créer/Modifier Profil"**
- Entrez votre **poids (kg)**, **taille (cm)**, **tour de taille (cm)**
- Sélectionnez votre **niveau d'entraînement**
- L'**IMC** se calcule automatiquement avec code couleur

### 2️⃣ Démarrer une Séance
- Cliquez sur **"Démarrer une Séance"**
- Choisissez le **jour** (Lundi, Mercredi ou Vendredi)
- Sélectionnez chaque **exercice**
- Cliquez sur **"Voir les étapes et conseils"** pour les détails
- Entrez le **nombre de répétitions** réalisées
- Pour les exercices avec élastique, entrez l'**aide en kg**
- Cliquez sur **"Commencer cet exercice"**
- Utilisez le **minuteur de repos** pour gérer la récupération

### 3️⃣ Voir l'Historique
- Cliquez sur **"Voir l'Historique"**
- Consultez toutes vos **séances enregistrées**
- Cliquez sur **"Exporter en ODS"** pour sauvegarder dans Excel

---

## 📅 Programme Hebdomadaire

### **Jour 1 - Lundi: Poitrine + Abdominaux**
- Pompes (progression selon niveau)
- Relevés de genoux/jambes

### **Jour 2 - Mercredi: Dos + Épaules**
- Tractions (progression selon niveau)
- Développé d'épaules

### **Jour 3 - Vendredi: Jambes + Abdominaux**
- Dips (progression selon niveau)
- Relevés de genoux/jambes

---

## 💪 Groupes Musculaires

### Poitrine
- **Débutant:** Pompes (genoux)
- **Intermédiaire:** Pompes classiques
- **Avancé:** Pompes en déclinaison

### Dos
- **Débutant:** Tractions assistées (élastique)
- **Intermédiaire:** Tractions classiques
- **Avancé:** Tractions lestées

### Jambes
- **Débutant:** Dips assistés (élastique)
- **Intermédiaire:** Dips sur chaise romaine
- **Avancé:** Dips lestés

### Abdominaux
- **Débutant:** Relevés de genoux assis
- **Intermédiaire:** Relevés de genoux suspendu (élastique)
- **Avancé:** Relevés de jambes tendues

### Épaules
- **Débutant:** Développé d'épaules léger (élastique)
- **Intermédiaire:** Développé d'épaules
- **Avancé:** Développé d'épaules strict

---

## 📊 Export des Données

Les données sont exportées dans un fichier **`fitness_log.ods`** (format OpenDocument Spreadsheet) contenant:
- ✅ Date et heure
- ✅ Poids
- ✅ Tour de taille
- ✅ IMC
- ✅ Nom de l'exercice
- ✅ Nombre de répétitions
- ✅ Aide élastique (kg)

---

## 🎨 Système de Couleurs IMC

| Catégorie | IMC | Couleur |
|-----------|-----|--------|
| Insuffisant | < 18.5 | 🔵 Bleu |
| Normal | 18.5 - 24.9 | 🟢 Vert |
| Surpoids | 25 - 29.9 | 🟠 Orange |
| Obésité | ≥ 30 | 🔴 Rouge |

---

## ⏱️ Minuteur de Repos

Trois options disponibles:
- **30 secondes** (défaut)
- **1 minute**
- **1 minute 30 secondes**

Sélectionnez, démarrez le minuteur, et l'application vous notifiera quand passer à l'exercice suivant.

---

## 📝 Notes Importantes

- Commencez chaque séance avec des **pompes** comme échauffement
- Respectez les **étapes détaillées** pour chaque exercice
- Augmentez progressivement la **difficulté** entre les niveaux
- Les **élastiques** sont optionnels mais recommandés au débutant
- La durée de séance est de **20-25 minutes**
- Reposez-vous entre les exercices selon les durées proposées

---

## 🔧 Configuration

Le fichier `config.json` vous permet de personnaliser:
- Durée des séances
- Options de repos
- Niveaux de difficulté
- Groupes musculaires
- Couleurs IMC

---

## 📱 Structure du Projet

```
fitness-app/
├── main.py              # Application principale
├── config.json          # Configuration
├── requirements.txt     # Dépendances
├── README.md           # Ce fichier
└── fitness_log.ods     # Export des données (généré)
```

---

## 🐛 Dépannage

**L'app ne démarre pas?**
- Vérifiez que Python 3.7+ est installé
- Relancez: `pip install -r requirements.txt`

**Export ODS ne fonctionne pas?**
- Assurez-vous que `odfpy` et `ezodf` sont installés
- Vérifiez les permissions d'écriture dans le dossier

**L'IMC ne s'affiche pas correctement?**
- Entrez des valeurs numériques valides
- Taille en **cm**, poids en **kg**

---

## 📄 Licence

Ce projet est libre d'utilisation et de modification.

---

## 👨‍💻 Auteur

Créé pour un programme de remise en forme personnalisé avec chaise romaine.

**Bon entraînement! 💪**
