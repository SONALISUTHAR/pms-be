from django.apps import AppConfig


class ApiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "api"

    def ready(self):
        #signal
        import api.Project.signal
        import api.Company.signal
        # import api.Employee.signal
        # import api.signals
        #models
        import api.Address.model
        import api.Comment.model
        import api.Company.model
        import api.Employee.model
        import api.Position.model
        import api.Project.model
        import api.Status.model
        import api.Subtasks.model
        import api.Tasks.model
        import api.Team.model