from django.http import HttpResponse

def show_userinfo(request):
    return HttpResponse("<h1>崔亚    20231201018</h1>")
