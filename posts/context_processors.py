from .models import SystemSetting

def system_settings(request):
    setting = SystemSetting.objects.first()  
    return {'system_setting': setting}
