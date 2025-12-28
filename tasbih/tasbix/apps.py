from django.apps import apps

def tasbix_app_installed():
    return apps.is_installed('tasbix')