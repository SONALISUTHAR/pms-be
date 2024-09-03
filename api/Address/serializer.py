from rest_framework import serializers
from api.Address.model import Address
class AddressSerializer(serializers.ModelSerializer):
    employee_name = serializers.SerializerMethodField()
    created_by_user = serializers.SerializerMethodField()
    updated_by_user = serializers.SerializerMethodField()
    company_name = serializers.SerializerMethodField()


    class Meta:
        model=Address
        # fields="__all__"
        fields=[
            'id',
            'address',
            'city',
            'state',
            'pincode',
            'company',
            'company_name',
            'employee',
            'employee_name',
            'created_by',
            'created_by_user',
            'updated_by',
            'updated_by_user',
            'created_at',
            'updated_at'
        ]
    def get_employee_name(self, obj):
        if obj.employee:
            return obj.employee.name
        return
    def get_created_by_user(self, obj):
        if obj.created_by:
            return obj.created_by.first_name
        return
    def get_updated_by_user(self, obj):
        if obj.updated_by:
            return obj.updated_by.first_name
        return
    def get_company_name(self, obj):
        if obj.company:
            return obj.company.name
        return