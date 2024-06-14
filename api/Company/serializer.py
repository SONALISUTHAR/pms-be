from rest_framework import serializers
from api.Company.model import Company
#from api.Address.serializer import AddressSerializer

class CompanySerializer(serializers.ModelSerializer):

    #address_details = AddressSerializer(source='address', read_only=True) # this will show all fields of Address model
    address_title = serializers.SerializerMethodField()

    class Meta:
        model=Company
        #fields="__all__"
        fields = [
            'id',
            'name',
            'address',        # Keep the FK field if you need it
            'address_title',  # Include the detailed address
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
    def get_address_title(self, obj):
        if obj.address:
            return obj.address.address  # Replace 'address' with the actual field name you want to include
        return None