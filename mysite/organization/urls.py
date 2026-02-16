
from django.urls import path
from organization import views


urlpatterns = [
    
    path("/",views.home,name="home"),
    path("login/",views.login,name="login"),
    path("apply/",views.apply_func,name="apply"),
    path("administration/",views.admin_func,name="admin"),
    path("logout/",views.admin_func,name="logout"),

]