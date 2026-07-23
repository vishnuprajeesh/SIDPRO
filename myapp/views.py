from django.shortcuts import render

# Create your views here.
from django.db.models import Max
from .models import user_login

def index(request):
    return render(request, './myapp/index.html')


def about(request):
    return render(request, './myapp/about.html')


def contact(request):
    return render(request, './myapp/contact.html')

########################################################
################ ADMIN ################################
def admin_login(request):
    if request.method == 'POST':
        un = request.POST.get('un')
        pwd = request.POST.get('pwd')
        #print(un,pwd)
        #query to select a record based on a condition
        ul = user_login.objects.filter(uname=un, passwd=pwd, u_type='admin')

        if len(ul) == 1:
            request.session['user_name'] = ul[0].uname
            request.session['user_id'] = ul[0].id
            return render(request,'./myapp/admin_home.html')
        else:
            msg = 'Invalid Uname or Password !!!'
            context ={ 'msg':msg }
            return render(request, './myapp/admin_login.html',context)
    else:
        msg = ''
        context ={ 'msg':msg }
        return render(request, './myapp/admin_login.html',context)


def admin_home(request):
    try:
        uname = request.session['user_name']
        print(uname)
    except:
        return admin_login(request)
    else:
        return render(request,'./myapp/admin_home.html')


def admin_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return admin_login(request)
    else:
        return admin_login(request)

def admin_changepassword(request):
    if request.method == 'POST':
        opasswd = request.POST.get('opasswd')
        npasswd = request.POST.get('npasswd')
        cpasswd = request.POST.get('cpasswd')
        uname = request.session['user_name']
        try:
            ul = user_login.objects.get(uname=uname,passwd=opasswd,u_type='admin')
            if ul is not None:
                ul.passwd=npasswd
                ul.save()
                context = {'msg': 'Password Changed'}
                return render(request, './myapp/admin_changepassword.html', context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/admin_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Err Not Changed'}
            return render(request, './myapp/admin_changepassword.html', context)
    else:
        context = {'msg': ''}
        return render(request, './myapp/admin_changepassword.html', context)

# 7. blacklist_master - id, pattern, action
from .models import blacklist_master
def admin_blacklist_master_add(request):
    if request.method == 'POST':

        pattern = request.POST.get('pattern')
        action = request.POST.get('action')
            
        bm_obj = blacklist_master(pattern=pattern, action=action )
        bm_obj.save()
        
        context = {'msg': 'Blacklist record added successfully'}
        return render(request, 'myapp/admin_blacklist_master_add.html',context)

    else:
        context = {'msg': ''}
        return render(request, 'myapp/admin_blacklist_master_add.html', context)

def admin_blacklist_master_view(request):
    msg = ''
    bm_list = blacklist_master.objects.all()        
    context = {'black_list':bm_list, 'type':'Black List Details', 'msg':msg}
    return render(request, './myapp/admin_blacklist_master_view.html',context)

def admin_blacklist_master_delete(request):
    id = request.GET.get('id')
    bm_obj = blacklist_master.objects.get(id=int(id))
    bm_obj.delete()
    msg = 'Blacklist record deleted'
    bm_list = blacklist_master.objects.all()        
    context = {'black_list':bm_list, 'type':'Black List Details', 'msg':msg}
    return render(request, './myapp/admin_blacklist_master_view.html',context)

def admin_user_details_view(request):
    ud_list = user_details.objects.all()
        
    context = {'user_list':ud_list, 'type':'User Details'}
    return render(request, './myapp/admin_user_details_view.html',context)

def admin_site_master_view(request):
    # user_id = int(request.session['user_id'])
    msg = ''
    ud_list = user_details.objects.all()
    
    sm_list = site_master.objects.all()        
    context = {'site_list':sm_list, 'user_list':ud_list, 'type':'Website Details', 'msg':msg}
    return render(request, './myapp/admin_site_master_view.html',context)

def admin_site_user_access_view(request):
    site_id = request.GET.get('site_id')
    msg = ''
    sua_list = site_user_access.objects.filter(site_id=int(site_id))        
    sud_list =site_user_details.objects.filter(site_id=int(site_id))
    
    context = {'page_list':sua_list, 'type':'Page Details', 
               'user_list': sud_list,
               'msg':msg, 'site_id':site_id}
    return render(request, './myapp/admin_site_user_access_view.html',context)

def admin_site_user_details_view(request):
    site_id = request.GET.get('site_id')
    msg = ''
    sud_list = site_user_details.objects.filter(site_id=int(site_id))        
    
    context = {'user_list':sud_list, 'type':'User Details', 
               'msg':msg, 'site_id':site_id}
    return render(request, './myapp/admin_site_user_details_view.html',context)

from .models import user_logs
def admin_logs_view(request):
    user_id = int(request.session['user_id'])
    msg = ''
    sm_list = user_logs.objects.all()        
    context = {'log_list':sm_list, 'type':'Log Details', 'msg':msg}
    return render(request, './myapp/admin_logs_view.html',context)

###########################################################################
########################### USER #########################################
from .models import user_details

def user_login_check(request):
    if request.method == 'POST':
        uname = request.POST.get('uname')
        passwd = request.POST.get('passwd')

        ul = user_login.objects.filter(uname=uname, passwd=passwd, u_type='user')
        print(len(ul))
        if len(ul) == 1:
            request.session['user_id'] = ul[0].id
            request.session['user_name'] = ul[0].uname
            context = {'uname': request.session['user_name']}
            #send_mail('Login','welcome'+uname,uname)
            return render(request, 'myapp/user_home.html',context)
        else:
            context = {'msg': 'Invalid Credentials'}
            return render(request, 'myapp/user_login.html',context)
    else:
        return render(request, 'myapp/user_login.html')

def user_home(request):

    context = {'uname':request.session['user_name']}
    return render(request,'./myapp/user_home.html',context)
    #send_mail("heoo", "hai", '@gmail.com')

# 2. user_details - id, user_id, fname, lname, email, contact, status
def user_details_add(request):
    if request.method == 'POST':

        fname = request.POST.get('fname')
        lname = request.POST.get('lname')

        email = request.POST.get('email')
        contact = request.POST.get('contact')
        password = request.POST.get('pwd')
        uname=email
        status = "new"

        ul = user_login(uname=uname, passwd=password, u_type='user')
        ul.save()
        user_id = user_login.objects.all().aggregate(Max('id'))['id__max']

        ud = user_details(user_id=user_id,fname=fname, lname=lname, 
                        contact=contact, email=email, status=status )
        ud.save()

        print(user_id)
        context = {'msg': 'User Registered'}
        return render(request, 'myapp/user_login.html',context)

    else:
        return render(request, 'myapp/user_details_add.html')

def user_changepassword(request):
    if request.method == 'POST':
        uname = request.session['user_name']
        new_password = request.POST.get('new_password')
        current_password = request.POST.get('current_password')
        print("username:::" + uname)
        print("current_password" + str(current_password))

        try:

            ul = user_login.objects.get(uname=uname, passwd=current_password)

            if ul is not None:
                ul.passwd = new_password  # change field
                ul.save()
                context = {'msg':'Password Changed Successfully'}
                return render(request, './myapp/user_changepassword.html',context)
            else:
                context = {'msg': 'Password Not Changed'}
                return render(request, './myapp/user_changepassword.html', context)
        except user_login.DoesNotExist:
            context = {'msg': 'Password Not Changed'}
            return render(request, './myapp/user_changepassword.html', context)
    else:
        return render(request, './myapp/user_changepassword.html')



def user_logout(request):
    try:
        del request.session['user_name']
        del request.session['user_id']
    except:
        return user_login_check(request)
    else:
        return user_login_check(request)


# 3. site_master - id, site_name, site_url, user_id, description, dt, tm, status
from .models import site_master
from datetime import datetime
def user_site_master_add(request):
    if request.method == 'POST':

        site_name = request.POST.get('site_name')
        site_url = request.POST.get('site_url')
        description = request.POST.get('description')
        status = "active"
        user_id = int(request.session['user_id'])
        now = datetime.now()
        dt = now.strftime("%Y-%m-%d")
        tm = now.strftime("%H:%M:%S")

        sm_obj = site_master(site_name=site_name, site_url=site_url,
                             description=description, user_id=user_id, 
                             dt=dt, tm=tm, status=status )
        sm_obj.save()
        
        context = {'msg': 'Website record added successfully'}
        return render(request, 'myapp/user_site_master_add.html',context)

    else:
        context = {'msg': ''}
        return render(request, 'myapp/user_site_master_add.html', context)

def user_site_master_view(request):
    user_id = int(request.session['user_id'])
    msg = ''
    sm_list = site_master.objects.filter(user_id=user_id)        
    context = {'site_list':sm_list, 'type':'Website Details', 'msg':msg}
    return render(request, './myapp/user_site_master_view.html',context)

def user_site_master_delete(request):
    id = request.GET.get('id')
    sm_obj = site_master.objects.get(id=int(id))
    sm_obj.delete()
    msg = 'Website record deleted'
    user_id = int(request.session['user_id'])
    sm_list = site_master.objects.filter(user_id=user_id)        
    context = {'site_list':sm_list, 'type':'Website Details', 'msg':msg}
    return render(request, './myapp/user_site_master_view.html',context)

# 4. site_user_details - id, site_id, user_role, dt, tm, status
from .models import site_user_details
from datetime import datetime
def user_site_user_details_add(request):
    if request.method == 'POST':

        site_id = request.POST.get('site_id')
        user_role = request.POST.get('user_role')
        status = "active"
        now = datetime.now()
        dt = now.strftime("%Y-%m-%d")
        tm = now.strftime("%H:%M:%S")
        user_id = int(request.session['user_id'])
        
        sud_obj = site_user_details(site_id=int(site_id), user_role=user_role,
                             dt=dt,tm=tm, 
                             status=status )
        sud_obj.save()
        
        context = {'msg': 'User added successfully', 'site_id':site_id}
        return render(request, 'myapp/user_site_user_details_add.html',context)

    else:
        site_id = request.GET.get('site_id')
        context = {'msg': '','site_id':site_id}
        return render(request, 'myapp/user_site_user_details_add.html', context)

def user_site_user_details_view(request):
    user_id = int(request.session['user_id'])
    site_id = request.GET.get('site_id')
    msg = ''
    sud_list = site_user_details.objects.filter(site_id=int(site_id))        
    
    context = {'user_list':sud_list, 'type':'User Details', 
               'msg':msg, 'site_id':site_id}
    return render(request, './myapp/user_site_user_details_view.html',context)

def user_site_user_details_delete(request):
    id = request.GET.get('id')
    sud_obj = site_user_details.objects.get(id=int(id))
    sud_obj.delete()
    msg = 'User record deleted'
    site_id = request.GET.get('site_id')
    sud_list = site_user_details.objects.filter(site_id=int(site_id))        
    
    context = {'user_list':sud_list, 'type':'User Details', 
               'msg':msg, 'site_id':site_id}
    return render(request, './myapp/user_site_user_details_view.html',context)




# 5. site_user_access - id, site_id, site_user_id, url , status
from .models import site_user_access, site_user_details
from datetime import datetime
def user_site_user_access_add(request):
    if request.method == 'POST':

        site_id = request.POST.get('site_id')
        url = request.POST.get('url')
        site_user_id = request.POST.get('site_user_id')
        status = "active"
        user_id = int(request.session['user_id'])
        
        sua_obj = site_user_access(site_id=int(site_id), url=url,
                             site_user_id=int(site_user_id), 
                             status=status )
        sua_obj.save()
        sud_list =site_user_details.objects.filter(site_id=int(site_id))
        context = {'msg': 'Pages  added successfully', 'user_list': sud_list,'site_id':site_id}
        return render(request, 'myapp/user_site_user_access_add.html',context)

    else:
        site_id = request.GET.get('site_id')
        sud_list =site_user_details.objects.filter(site_id=int(site_id))
        context = {'msg': '',
                   'user_list': sud_list,
                   'site_id':site_id}
        return render(request, 'myapp/user_site_user_access_add.html', context)

def user_site_user_access_view(request):
    user_id = int(request.session['user_id'])
    site_id = request.GET.get('site_id')
    msg = ''
    sua_list = site_user_access.objects.filter(site_id=int(site_id))        
    sud_list =site_user_details.objects.filter(site_id=int(site_id))
    
    context = {'page_list':sua_list, 'type':'Page Details', 
               'user_list': sud_list,
               'msg':msg, 'site_id':site_id}
    return render(request, './myapp/user_site_user_access_view.html',context)

def user_site_user_access_delete(request):
    id = request.GET.get('id')
    sua_obj = site_user_access.objects.get(id=int(id))
    sua_obj.delete()
    msg = 'Page record deleted'
    site_id = request.GET.get('site_id')
    sua_list = site_user_access.objects.filter(site_id=int(site_id))        
    su_list =site_user_access.objects.all()
    
    context = {'page_list':sua_list, 'type':'Page Details', 
               'user_list': su_list,
               'msg':msg, 'site_id':site_id}
    return render(request, './myapp/user_site_user_access_view.html',context)


from .models import user_logs
def user_logs_view(request):
    user_id = int(request.session['user_id'])
    msg = ''
    sm_list = user_logs.objects.all()        
    context = {'log_list':sm_list, 'type':'Log Details', 'msg':msg}
    return render(request, './myapp/user_logs_view.html',context)

from .models import blacklist_master
def user_blacklist_master_add(request):
    if request.method == 'POST':

        pattern = request.POST.get('pattern')
        action = request.POST.get('action')
            
        bm_obj = blacklist_master(pattern=pattern, action=action )
        bm_obj.save()
        
        context = {'msg': 'Blacklist record added successfully'}
        return render(request, 'myapp/user_blacklist_master_add.html',context)

    else:
        context = {'msg': ''}
        return render(request, 'myapp/user_blacklist_master_add.html', context)

def user_blacklist_master_view(request):
    msg = ''
    bm_list = blacklist_master.objects.all()        
    context = {'black_list':bm_list, 'type':'Black List Details', 'msg':msg}
    return render(request, './myapp/user_blacklist_master_view.html',context)





###########################################################################################
from django.http import HttpResponse
from django.urls import get_resolver

def list_urls_view(request):
    resolver = get_resolver()
    urls = []

    def extract_patterns(patterns, prefix=""):
        for p in patterns:
            
            if hasattr(p, "url_patterns"):  # included urls (include())
                extract_patterns(p.url_patterns, prefix + str(p.pattern))
            else:
                
                urls.append(prefix + str(p.pattern))

    extract_patterns(resolver.url_patterns)

    # Render as simple HTML
    html = "<h1>Registered URL Patterns</h1><ul>"
    for u in urls:
        html += f"<li>{u}</li>"
    html += "</ul>"
    return HttpResponse(html)