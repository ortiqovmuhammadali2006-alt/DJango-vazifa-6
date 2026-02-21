from django.urls import path

from .views import home,service_by_category,mechanic_detail,service_detail,create_category_service,create_service,create_mechanic

urlpatterns = [ 
    path('',home,name='home'),
    path('service_category/<int:mechanic>/', service_by_category, name='service_by_category'),
    path('mechanic/<int:id>/',mechanic_detail,name='mechanic'),
    path('service/<int:pk>/',service_detail,name='service'),
    path('create/category/service/',create_category_service,name="create_category_service"),
    path('create/service/',create_service, name='create_service'),
    path('create/mechanic/',create_mechanic,name="create_mechanic")
]