from django.urls import path
from base import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add, name='add'),
    path('update/<int:pk>', views.update, name='update'),
    path('confirm_delete/<int:pk>', views.confirm_delete,name='confirm_delete'),
    path('delete_/<int:pk>', views.delete_, name='delete_'),
    path('trash/', views.trash, name='trash'),
    path('clear_all/', views.clear_all, name='clear_all'),
    path('restore_all', views.restore_all,name='restore_all')
]
