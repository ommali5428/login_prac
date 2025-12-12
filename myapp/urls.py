from django.contrib import admin
from django.urls import path
from .views import index,login,register,add_student,edit_student,delete_student

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('',index,name="index"),
    path('login/',login,name="login"),
    path('register/',register,name="register"),
    path('add/',add_student,name="add_student"),
    path('edit/<int:id>',edit_student,name="edit_student"),
    path('delete/<int:id>',delete_student,name="delete_student"),

]
