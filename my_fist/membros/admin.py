from django.contrib import admin
from .models import Membro

# Register your models here.
class MemberAdmin(admin.ModelAdmin):
    list_display = ("nome", "sobrenome", "data_entrada")

admin.site.register(Membro, MemberAdmin)