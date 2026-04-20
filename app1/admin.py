from django.contrib import admin
from .models import Todolist
# Register your models here.
@admin.register(Todolist)
class TodolistAdmin(admin.ModelAdmin):
   list_display = ['id','name','description','status']
   list_editable = ['status']
   search_fields = ['name']
   list_filter = ['status']
   list_per_page = 5

# admin.site.register(Todolist, TodolistAdmin)