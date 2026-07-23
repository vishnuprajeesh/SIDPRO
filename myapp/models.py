from django.db import models

# Tables
# ----------

# 1. user_login - id, uname, passwd, u_type
# 2. user_details - id, user_id, fname, lname, email, contact, status
# 3. site_master - id, site_name, site_url, user_id, description, dt, tm, status
# 4. site_user_details - id, site_id, user_role, dt, tm, status
# 5. site_user_access - id, site_id, site_user_id, url , status
# 6. site_access_logs - id, site_id, url, dt, tm, status
# 7. blacklist_master - id, pattern, action
# 8. user_logs - id, user_id, action, dt, tm, status

# Create your models here.

# 1. user_login - id, uname, passwd, u_type
class user_login(models.Model):
    uname = models.CharField(max_length=100)
    passwd = models.CharField(max_length=25)
    u_type = models.CharField(max_length=10)

    def __str__(self):
        return f'{self.id} - {self.uname}'

# 2. user_details - id, user_id, fname, lname, email, contact, status
class user_details(models.Model):
    user_id = models.IntegerField()
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    # gender = models.CharField(max_length=25)
    # age = models.IntegerField()
    # addr = models.CharField(max_length=500)
    # pin = models.IntegerField()
    contact = models.CharField(max_length=50)
    email = models.CharField(max_length=25)
    status = models.CharField(max_length=100)
    
    def __str__(self):
        return f'{self.id} - {self.fname}'

# 3. site_master - id, site_name, site_url, user_id, description, dt, tm, status
class site_master(models.Model):
    # - id
    site_name = models.CharField(max_length=200)
    site_url = models.CharField(max_length=300)
    user_id = models.IntegerField()
    description = models.CharField(max_length=1000)
    dt = models.CharField(max_length=20)
    tm = models.CharField(max_length=20)
    status = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.id} - {self.site_name}'

# 4. site_user_details - id, site_id, user_role, dt, tm, status
class site_user_details(models.Model):
    # - id
    site_id = models.IntegerField()
    user_role = models.CharField(max_length=1000)
    dt = models.CharField(max_length=30)
    tm = models.CharField(max_length=30)
    status = models.CharField(max_length=100)

# 5. site_user_access - id, site_id, site_user_id, url , status
class site_user_access(models.Model):
    # - id
    site_id = models.IntegerField()
    site_user_id = models.IntegerField()
    url = models.CharField(max_length=300)
    status = models.CharField(max_length=100)

# 6. site_access_logs - id, site_id, url, dt, tm, status
class site_access_logs(models.Model):
    # - id
    site_id = models.IntegerField()
    url = models.CharField(max_length=300)
    dt = models.CharField(max_length=30) 
    tm = models.CharField(max_length=30)
    status = models.CharField(max_length=100)

# 7. blacklist_master - id, pattern, action
class blacklist_master(models.Model):
    # - id
    pattern = models.CharField(max_length=1000)
    action = models.CharField(max_length=100)

# 8. user_logs - id, user_id, action, dt, tm, status
class user_logs(models.Model):
    # - id
    user_id = models.IntegerField()
    action = models.CharField(max_length=300)
    dt = models.CharField(max_length=30)
    tm = models.CharField(max_length=30)
    status = models.CharField(max_length=100)

