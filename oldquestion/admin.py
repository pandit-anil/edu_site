from django.contrib import admin
from .models import *

class MCQInline(admin.TabularInline):
    model = Exam_MCQ
    extra = 1

class PartAdmin(admin.ModelAdmin):
    inlines = [MCQInline]
    list_display = ['name', 'exam']

admin.site.register(Exam)
admin.site.register(Exam_Part, PartAdmin)
admin.site.register(Exam_MCQ)
