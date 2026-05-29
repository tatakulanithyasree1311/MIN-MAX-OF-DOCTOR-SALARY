from rest_framework.serializers import ModelSerializer
from app1.models import Doctor
class DocSerializer(ModelSerializer):
    class Meta:
        model=Doctor
        fields='__all__'
        