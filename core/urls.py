from django.contrib import admin
from django.urls import path
from veg.views import veg_view, veg_delete, veg_update, veg_detail ,login_page, register_page, veg_add,dashboard,logout_page
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.urls import path, include
from django.conf import settings
from api.views import get_users, create_user, user_detail
urlpatterns = [
    path('', login_page, name='login'),
    path('register/', register_page, name='register'),
    path('add/', veg_add, name='veg_add'),
    path('dashboard/', dashboard, name='dashboard'),
    path('veg/logout/', logout_page, name='logout'),
    #path('', veg_view, name='home'),
    path('veg/', veg_view, name='veg_view'),
    path('recipe/<int:id>/', veg_detail, name='veg_detail'),
    path('update/<int:id>/', veg_update, name='veg_update'),
    path('delete/<int:id>/', veg_delete, name='veg_delete'),
    path('admin/', admin.site.urls),
    path('api/', get_users, name='user-list'),
    path('users/', create_user, name='user-list-create'),
    path('users/<int:pk>/', user_detail, name='user-detail'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += staticfiles_urlpatterns()





