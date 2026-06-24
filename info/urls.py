"""
URL configuration for info project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from myapp import views
from myapp.admin import generate_summary_report

urlpatterns = [

    ##### Admin #########
    path('admin/', admin.site.urls),


    ######## Login Register #############
    path('', views.register, name='register'),
    path('registerdata', views.registerdata, name='registerdata'),
    path('logindata', views.logindata, name='logindata'),
    path('logout', views.logout, name='logout'),
    path('forgot_password/', views.forgot_password, name='forgot_password'),

    ###### Index Main Page ##########
    path('index_4',views.index_4,name='index_4'),


    ###### Profile Datas ##########
    path('userprofile',views.userprofile,name='userprofile'),
    path('userprodata',views.userprodata,name='userprodata'),
    path('docprodata',views.docprodata,name='docprodata'),
    path('doctorprofile',views.doctorprofile,name='doctorprofile'),
    path('userprodata',views.userprodata,name='userprodata'),


    ########## Show Profiles ##########
    path('showuser', views.showuser, name='showuser'),
    path('showdoctor', views.showdoctor, name='showdoctor'),


    ###### Pet #######
    path('pet',views.pet,name='pet'),
    path('petdata',views.petdata,name='petdata'),


    ##### Notes Create And Read ###########
    path('notes', views.notes, name='notes'),
    path('notedata', views.notedata, name='notedata'),
    path('Notesread', views.Notesread, name='Notesread'),


    ###### Create, Cancel, Delete, Done Alarm #############
    path('alarm-manage/', views.alarm_manage, name='alarm_manage'),
    path('alarm-add/', views.add_alarm, name='add_alarm'),
    path('alarm-status/<int:alarm_id>/<str:new_status>/', views.alarm_status, name='alarm_status'),
    path('alarm-delete/<int:alarm_id>/', views.delete_alarm, name='delete_alarm'),


    ###### Create Schedule #########
    path('schedule',views.schedule,name='schedule'),
    path('schdata',views.schdata,name='schdata'),


    ######## Show Doctors, Appointment, Payment #########
    path('appointment/<int:id>/',views.appointment,name='appointment'),
    path('payment_success',views.payment_success,name='payment_success'),
    path('docappoint',views.docappoint,name='docappoint'),
    path('doctor_appointments/', views.doctor_appointments, name='doctor_appointments'),
    path('mark-completed/<int:app_id>/', views.mark_as_completed, name='mark_as_completed'),


    ###### Generate Report #########
    path('generate-report/', generate_summary_report, name='generate_report'),


    ######### Feedback ###########
    path('feedback/', views.feedback,name='feedback'),
    path('feedbackdata/', views.feedbackdata,name='feedbackdata'),


    ######## Contact Page ###########
    path('contact', views.contact, name='contact'),
    path('contdetails', views.contdetails, name='contdetails'),


    ####### About Error FAQ #################
    path('about', views.about, name='about'),
    # path('error', views.error, name='error'),
    path('faq', views.faq, name='faq'),


    ######### Terms and Conditions & Privacy Policy #############
    path('term_condition', views.term_condition, name='term_condition'),
    path('privacy', views.privacy, name='privacy'),


]+ static(settings.MEDIA_URL,document_root =settings.MEDIA_ROOT)




