from django.shortcuts import render

class DefaultViewMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # This runs before your actual view
        response = self.default_view(request)

        if response:  # if default_view returns something, stop there
            return response  

        # Otherwise continue to the actual view
        response = self.get_response(request)
        return response

    def default_view(self, request):
        # Example: show a splash page only once per session
        print(request.build_absolute_uri(), '***')
        
        if not request.session.get("visited"):
            print('Here',request.build_absolute_uri())
            request.session["visited"] = True
            
            context = {'visited':request.build_absolute_uri()}
            return render(request, "./myapp/default.html", context)  # first page seen
        else:
            del request.session['visited']
        # Returning None means "continue to normal view"
        return None



# myapp/middleware.py
import re
from django.http import HttpResponseForbidden, Http404
from django.utils.functional import cached_property
from myapp.models import blacklist_master, user_logs
from datetime import datetime
from django.urls import get_resolver

class URLFilterMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self._rules = None  # will hold compiled regex rules

    @cached_property
    def rules(self):
        """Load and compile rules from DB (lazy load, cached)."""
        rules = []

        rules.append({
            "pattern": re.compile(r"\.\./"),       # block directory traversal
            "action":"block",
        })
        for rule in blacklist_master.objects.all():
            rules.append({
                "pattern": re.compile(rule.pattern),
                "action": rule.action,
            })
        
        allowed_urls = [
            'index',
            'myapp/','myapp/index',
            'myapp/about','myapp/contact',
            'myapp/admin_login','myapp/admin_changepassword',
            'myapp/admin_logout','myapp/admin_home',
            'myapp/admin_blacklist_master_add',
            'myapp/admin_blacklist_master_delete',
            'myapp/admin_blacklist_master_view',
            'myapp/admin_user_details_view',
            'myapp/admin_site_master_view',
            'myapp/admin_site_user_access_view',
            'myapp/admin_site_user_details_view',
            'myapp/user_login',
            'myapp/user_logout',
            'myapp/user_home',
            'myapp/user_details_add',
            'myapp/user_changepassword',
            'myapp/user_site_master_add',
            'myapp/user_site_master_view',
            'myapp/user_site_master_delete',
            'myapp/user_site_user_access_view',
            'myapp/user_site_user_access_delete',
            'myapp/user_site_user_access_add',
            'myapp/user_site_user_details_view',
            'myapp/user_site_user_details_delete',
            'myapp/user_site_user_details_add',
            'myapp/user_logs_view',
            'myapp/show-urls/',
        ]

        
        for u in allowed_urls:        
            rules.append({
            "pattern": re.compile(u),       # block directory traversal
            "action":"ignore",
            })
        
        return rules

    def __call__(self, request):
        path = request.path
        # 8. user_logs - id, user_id, action, dt, tm, status
        user_id =0
        action=path
        now = datetime.now()
        dt = now.strftime("%Y-%m-%d")
        tm = now.strftime("%H:%M:%S")
        # Check against rules
        for rule in self.rules:
            if rule["pattern"].search(path):
                if rule["action"] == "block":
                    status = 'block'
                    ulogs = user_logs(user_id=user_id, action=action, dt=dt, tm=tm, status=status)
                    ulogs.save()
                    return HttpResponseForbidden("Blocked URL pattern")
                elif rule["action"] == "ignore":
                    status = 'ok'
                    ulogs = user_logs(user_id=user_id, action=action, dt=dt, tm=tm, status=status)
                    ulogs.save()
        
                    return self.get_response(request)  # just pass through

        # return self.get_response(request)
        status = 'block'
        ulogs = user_logs(user_id=user_id, action=action, dt=dt, tm=tm, status=status)
        ulogs.save()
        
        return HttpResponseForbidden("Blocked URL pattern")



from .progesi.detector import progesi_detect
from .sidnet.predictor import sidnet_detect
# import logging

# logger = logging.getLogger("security")

class HybridSQLiMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Collect all input values
        values = []

        values.extend(request.GET.values())
        values.extend(request.POST.values())

        for value in values:
            value = value.strip("'").strip('"')
            # ---------- Layer 1: PROGESI ----------
            print('#####', value, progesi_detect(value))
            if progesi_detect(value):
                # self.log_attack("PROGESI", value, request)
                # return self.get_response(request)
                ################
                user_id =0
                action=str(value)
                now = datetime.now()
                dt = now.strftime("%Y-%m-%d")
                tm = now.strftime("%H:%M:%S")
                status = f'PROGESI block'
                ulogs = user_logs(user_id=user_id, action=action, dt=dt, tm=tm, status=status)
                ulogs.save()

                ##########################
                return self.block("PROGESI")

            # ---------- Layer 2: SIDNet ----------
            if sidnet_detect(value):
                ################
                user_id =0
                action=str(value)
                now = datetime.now()
                dt = now.strftime("%Y-%m-%d")
                tm = now.strftime("%H:%M:%S")
                status = f'SIDNET block'
                ulogs = user_logs(user_id=user_id, action=action, dt=dt, tm=tm, status=status)
                ulogs.save()

                ##########################
                return self.block("SIDNet")

        return self.get_response(request)

    def block(self, source):
        return HttpResponseForbidden(
            f"403 Forbidden – SQL Injection detected by {source}"
        )

    # def log_attack(self, source, payload, request):
    #     logger.warning(
    #         "SQL Injection detected",
    #         extra={
    #             "source": source,
    #             "payload": payload,
    #             "path": request.path,
    #             "ip": request.META.get("REMOTE_ADDR")
    #         }
    #     )
