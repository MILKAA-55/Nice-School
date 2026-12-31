# Installer/Configurer le serveur

Pour le choix de l'os, je vous conseille Debian, stable, non rolling release et magnifique !

## 1. Prérequis : 

- `git`
- `python3`
- `python3-venv`

Pour les installer rapidement sur Debian / Ubuntu :

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y git python3 python3-venv

``` 

## 2. Installation 

Clonez le dépot : 

``` bash
git clone [https://github.com/MILKAA-55/](https://github.com/MILKAA-55/)<Nice-School>.git
cd <nice-school>
```

Créer et activer l'environnement virtuel : 

``` bash
python3 -m venv .venv
source .venv/bin/activate

```

Installation des dépendances : ``` pip install -r requirements.txt  ```

## 3. Lancer le serveur!

Parfait ! Après cela, vous pouvez lancer la commande "ip a", qui listera les interfaces réseau de la machine, leur état et leurs adresses, reperé la ligne commençant par `unit `

"python3 ping.py", et rejoignez 