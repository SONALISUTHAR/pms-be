from rest_framework import serializers
from api.Employee.model import Employee

class EmployeeSerializer(serializers.ModelSerializer):

    # address_title = serializers.SerializerMethodField()
    # position_title = serializers.SerializerMethodField()
    company_name = serializers.SerializerMethodField()

    class Meta:
        model=Employee
        #fields="__all__"
        fields=[
            'id',
            'name',
            'email',
            # 'address',
            # 'address_title',
            'phone',
            'about',
            # 'position',
            # 'position_title',
            'company',
            'company_name',
            'created_at',
            'updated_at',
            'timestamp',
            'user'
        ]

    # def get_address_title(self, obj):
    #     if obj.address:
    #         return obj.address.address
    #     return 
    # def get_position_title(self, obj):
    #     if obj.position:
    #         return obj.position.title
    #     return
    def get_company_name(self, obj):
        if obj.company:
            return obj.company.name
        return

