from django.urls import path
from . import views

urlpatterns = [
    path('', views.index), #/horoscopo/
    path('<int:signo>', views.horoscopo_por_signo_por_numero), #horoscopo/2
    path('<str:signo>', views.horoscopo_por_signo, name="horoscopo_str") # /horoscopo/loquesea

    #path('aries', views.aries),  #/horoscopo/aries No olvidar poner comas
    #path('tauro', views.tauro)

]
