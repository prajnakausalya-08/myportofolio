from django.urls import path
from main import api_views
from rest_framework.authtoken.views import obtain_auth_token

app_name = "api"
urlpatterns = [
    path("projects/", api_views.project_list, name="project-list"),
    path("projects/<uuid:project_id>/", api_views.project_detail, name="project-detail"),
    path("education/", api_views.education_list, name="education-list"),
    path("education/<int:education_id>/", api_views.education_detail, name="education-detail"),
    path("education/<int:education_id>/star/", api_views.education_star, name="education-star"),
    path("auth/token/", obtain_auth_token, name="token-login"),
    path("auth/logout/", api_views.api_logout, name="token-logout"),
]
