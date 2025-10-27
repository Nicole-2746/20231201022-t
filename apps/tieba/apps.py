from django.apps import AppConfig

class TiebaConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.tieba'
    label = 'tieba'
    verbose_name = '贴吧管理'