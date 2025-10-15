from django.contrib import admin
from .models import Subject, Assignment

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'due_date', 'completed')
    list_filter = ('subject', 'completed')
    search_fields = ('title', 'description')
