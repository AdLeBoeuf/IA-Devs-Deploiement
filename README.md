# Restitution de l'exercice - Construire et lire un premier modèle

**1. Qu’a-t-on voulu prédire ?**
Nous avons cherché à prédire la variable cible `urgent` (0 ou 1) à partir des caractéristiques du ticket (nombre de mots, heure, client premium, etc.). C'est un problème de classification binaire.

**2. Le modèle semble-t-il utile ?**
Oui, le modèle classifie parfaitement les données de test (100% d'accuracy). Il permettrait d'automatiser le tri des tickets et de prioriser les interventions critiques.

**3. Quelle métrique vous paraît la plus importante ici ?**
Le **Rappel (Recall)** pour la classe "urgent" (1). Il est crucial de ne rater aucun ticket urgent (minimiser les faux négatifs), même si cela implique quelques fausses alertes.

**4. Quelle limite principale avez-vous identifiée ?**
La taille extrêmement réduite du jeu de données (seulement 20 lignes). Avec si peu d'exemples, les métriques de performance sont peu fiables et le modèle risque de très mal généraliser sur de nouvelles données réelles (risque de surapprentissage).
