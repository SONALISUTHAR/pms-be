from rest_framework import serializers
from api.Company.model import Company

class CompanySerializer(serializers.ModelSerializer):
    # address_title = serializers.SerializerMethodField()
    class Meta:
        model=Company
        #fields="__all__"
        fields = [
            'id',
            'name',
            # 'address',
            # 'address_title',
            'description',
            'type',
            'active',
            'contact_person',
            'contact_phone',
            'contact_email',
            'created_at',
            'updated_at',
            'timestamp'
        ]
    # def get_address_title(self, obj):
    #     if obj.address:
    #         return obj.address.address
    #     return None