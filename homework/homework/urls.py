from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.auth import views as auth_views


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("library.urls")),
    path('login/', auth_views.LoginView.as_view(template_name = 'login.html',  redirect_authenticated_user = True), name='login' ),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout' ),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
