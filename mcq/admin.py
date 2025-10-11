from django.contrib import admin
from .models import *

class MCQInline(admin.StackedInline):  # Changed from TabularInline to StackedInline
    model = MCQ
    extra = 1

class PartAdmin(admin.ModelAdmin):
    inlines = [MCQInline]
    list_display = ['name', 'topic']

admin.site.register(Topic)
admin.site.register(Part, PartAdmin)
admin.site.register(MCQ)
