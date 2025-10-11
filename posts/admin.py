from django.contrib import admin
from .models import SystemSetting,Note_Topic,Notes


admin.site.register(Note_Topic)
admin.site.register(Notes)
admin.site.register(SystemSetting)

