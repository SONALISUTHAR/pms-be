from rest_framework import serializers
from api.company.model import company
class CompanySerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=company
        fields="__all__"