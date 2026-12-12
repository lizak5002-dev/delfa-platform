"""
URL configuration for delfa_platform project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path, include
from django.contrib.auth import views as auth_views
from users.views import home, diary_view, profile_view, register_view, child_profile
from courses.views import course_list, my_courses, parent_courses
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", home, name="home"),
    path("api/", include("integrations.urls")),
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("courses/", course_list, name="course_list"),
    path("diary/", diary_view, name="diary"), 
    # path("api/", include("integrations.urls")),
    path("profile/", profile_view, name="profile"),
    path("register/", register_view, name="register"),
    path("portfolio/", include("portfolio.urls")),
    path("contracts/", include("contracts.urls")),
    path("requests/", include("requests.urls")),
    path('my-courses/', my_courses, name='my_courses'),
    path('parent-courses/', parent_courses, name='parent_courses'),
    path('appeals/', include('core.urls')),
    path('child/<int:student_id>/', child_profile, name='child_profile'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)