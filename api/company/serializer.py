from rest_framework import serializers
from api.Company.model import Company
class CompanySerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=Company
        fields="__all__"