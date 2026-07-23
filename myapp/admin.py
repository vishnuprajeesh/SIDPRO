from django.contrib import admin

# Register your models here.
# user_login , user_details , site_master 
# site_user_details , site_user_access , site_access_logs 
# blacklist_master , user_logs
from .models import user_login, user_details, site_master 

from.models import site_user_details , site_user_access , site_access_logs 
from.models import blacklist_master , user_logs


admin.site.register(user_login)
admin.site.register(user_details)
admin.site.register(site_master)
admin.site.register(site_user_details) 
admin.site.register(site_user_access) 
admin.site.register(site_access_logs) 
admin.site.register(blacklist_master) 
admin.site.register(user_logs)