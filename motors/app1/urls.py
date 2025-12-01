from django.urls import path
from . import views

urlpatterns = [
    
    path('home',views.home,name='home' ),

    path('form',views.formy ),
    path('one/<str:pk>',views.one,name='one' ),
    path('update/<str:pk>',views.update,name='update' ),
    path('delete/<str:pk>',views.delete,name='delete' )

]
