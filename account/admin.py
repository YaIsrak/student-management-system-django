from django.contrib import admin
from .models import Account

# Register your models here.
class AccountAdmin(admin.ModelAdmin):
    list_display = ('email', 'username', 'name', 'is_admin', 'is_teacher', 'is_active')
    search_fields = ('email', 'username', 'name')
    readonly_fields = ('date_joined', 'last_login')

    filter_horizontal = ()
    list_filter = ('is_admin', 'is_teacher', 'is_active')
    fieldsets = ()

admin.site.register(Account, AccountAdmin)