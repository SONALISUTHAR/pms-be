from django.contrib import admin
from api.Company.model import Company
from api.Employee.model import Employee
from api.Project.model import Project
from api.Status.model import Status
from api.Tasks.model import Tasks
from api.Comment.model import Comment
from api.Address.model import Address
from api.Subtasks.model import Subtasks

# Register your models here.
admin.site.register(Company)
admin.site.register(Employee)
admin.site.register(Project)
admin.site.register(Status)
admin.site.register(Tasks)
admin.site.register(Comment)
admin.site.register(Address)
admin.site.register(Subtasks)