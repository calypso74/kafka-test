

🌦️ Dashboard Météo Temps Réel (Kafka + Django)
Petit projet d'apprentissage pour afficher la température de Chexbres en direct en utilisant une architecture pilotée par les événements. Les données sont récupérées via l'API Open-Meteo, transitent par un broker Kafka, et sont poussées vers le navigateur via WebSockets (Django Channels).

🏗️ Architecture du projet
Le projet est découpé en 4 services Docker :

Kafka : Le broker qui centralise les messages.

Producer : Script Python qui fetch l'API météo toutes les 30s et envoie la donnée dans le topic weather_topic.

Consumer : Commande Django qui écoute Kafka et redistribue les messages aux WebSockets.

Web : Serveur Django (Daphne) qui sert l'interface frontend.

🚀 Lancement rapide
Pré-requis
Docker & Docker Compose installé.

Port 8000 et 9092 libres sur votre machine.

Installation
Cloner le dépôt et se placer à la racine.

Lancer les containers (le premier build peut prendre 1-2 minutes) :

Bash
docker-compose up --build
Accéder à l'interface :
Rendez-vous sur http://localhost:8000.

🛠️ Commandes utiles
Voir ce qui circule dans Kafka (Logs du Consumer) :

Bash
docker-compose logs -f consumer
Vérifier les envois du Producer :

Bash
docker-compose logs -f producer
Tout arrêter proprement : 

Bash
docker-compose down


📝 Notes techniques
Le frontend utilise du JavaScript vanilla pour écouter le WebSocket.

Le SECRET_KEY de Django est actuellement en mode insecure pour faciliter le test local.

Si Kafka met du temps à démarrer, le Consumer et le Producer attendent quelques secondes (via un sleep dans le Docker Compose) pour éviter les erreurs de connexion au boot.