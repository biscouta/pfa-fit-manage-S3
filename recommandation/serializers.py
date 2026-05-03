from rest_framework import serializers

# Pour l'instant, pas de modèle spécifique pour les recommandations
class RecommandationSerializer(serializers.Serializer):
    cours_recommandes = serializers.ListField(child=serializers.IntegerField())