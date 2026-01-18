from django.contrib import admin
from django.urls import path
from payroll.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='home'),
    path('registration/',registration,name='registration'),
    path('loginPage/',loginPage,name='loginPage'),
    path('salarylist/',salarylist,name='salarylist'),
    path('addsalary/',addsalary,name='addsalary'), 
    path('singlesalary/',singlesalary,name='singlesalary'),    
    path('edit/<int:id>/', updatesalary, name='Edit'),
    path('delete/<int:id>/', deletesalary, name='delete'), 
    

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)