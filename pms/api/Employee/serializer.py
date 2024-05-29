from rest_framework import serializers
from api.Employee.model import Employee
class EmployeeSerializer(serializers.HyperlinkedModelSerializer):
    # name=serializers.CharField(max_length=100)
    class Meta:
        model=Employee
        fields="__all__"

    # def validate(self, data):
    #     name = data.get('name', '')
        # if any(char.isdigit() for char in name):
            # raise serializers.ValidationError("Name ca nnot contain digits.")
        # return data
