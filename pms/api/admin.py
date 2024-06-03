from django.contrib import admin
from api.company.model import company
from api.Employee.model import Employee
from api.project.model import project
from api.status.model import status
from api.tasks.model import tasks
from api.comment.model import comment
from api.member.model import member


# Register your models here.
admin.site.register(company)
admin.site.register(Employee)
admin.site.register(project)
admin.site.register(status)
admin.site.register(tasks)
admin.site.register(comment)
admin.site.register(member)