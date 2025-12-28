# 📘 Lab 9 – Intégration Python et Administration MySQL / MariaDB

## 🎯 Objectif du Lab

Mettre en place une intégration Python complète avec MySQL/MariaDB en utilisant :
* un connecteur natif avec pooling,
* un ORM (SQLAlchemy),
* une CLI Python pour l'administration courante,
* un script automatisé de sauvegarde,
* et découvrir les fonctionnalités d'administration de MySQL Workbench.

## 🛠️ Environnement de travail

* **Système** : Windows
* **Base de données** : MariaDB / MySQL
* **Python** : 3.x
* **Outils & bibliothèques** :
   * `mysql-connector-python`
   * `SQLAlchemy`
   * `PyMySQL`
   * `Click`
   * MySQL Workbench

## 📁 Structure du projet

```
Lab9/
│── venv/
│── db.py
│── models.py
│── cli.py
│── backup.py
│── README.md
│── dump_universite_YYYYMMDD_HHMMSS.sql
```

## 🚀 Étape 1 – Préparation de l'environnement Python

```bash
python -m venv venv
venv\Scripts\activate
pip install mysql-connector-python sqlalchemy pymysql click
```

## 🔗 Étape 2 – Connexion MySQL avec Pooling (`db.py`)

* Mise en place d'un pool de connexions MySQL
* Réutilisation efficace des connexions
* Connexion à la base `universite`

**Fonction principale :**

```python
def get_conn():
    return pool.get_connection()
```

## 🧱 Étape 3 – ORM SQLAlchemy (`models.py`)

* Définition des modèles avec SQLAlchemy
* Mapping objet–relationnel
* Création automatique des tables avec :

```python
Base.metadata.create_all(engine)
```

## 🖥️ Étape 4 – CLI Python avec Click (`cli.py`)

**Fonctionnalités implémentées :**
* Ajouter un cours
* Lister les cours

**Exemples d'utilisation :**

```bash
python cli.py add-course "Programmation Python" --credits 4
python cli.py list-courses
```

**Table concernée :**

```sql
COURS(id, intitule, credits)
```

## 💾 Étape 5 – Sauvegarde automatisée (`backup.py`)

* Appel de `mysqldump` depuis Python
* Génération automatique d'un fichier horodaté

```bash
python backup.py
```

**Exemple de fichier généré :**

```
dump_universite_20251228_153210.sql
```

## 🧰 Étape 6 – Administration avec MySQL Workbench

**Fonctionnalités explorées :**
* Server Status
* Performance Dashboard
* User and Privileges
* Data Export / Import

**Actions réalisées :**
* Connexion au serveur local
* Visualisation des performances
* Création d'un utilisateur avec droits restreints
* Export et import de la base `universite`

## 📦 Livrables

✔ **Fichiers Python :**
* `db.py`
* `models.py`
* `cli.py`
* `backup.py`

✔ **Sauvegarde SQL :**
* `dump_universite_20251228_220436.sql`

