from django.contrib import admin
from .models import Deadline

@admin.register(Deadline)
class DeadlineAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'due_date')
    list_filter = ('subject', 'due_date')
    search_fields = ('title', 'subject')
    ordering = ('due_date',)
