from django.urls import path

from .views import HomePageVideoListView, ProjectViewSet

urlpatterns = [
    path(
        "homepage/videos/",
        HomePageVideoListView.as_view(),
        name="homepage-videos",
    ),
    path(
        "projects/",
        ProjectViewSet.as_view({"get": "list"}),
        name="project-list",
    ),
    path(
        "projects/<slug:slug>/",
        ProjectViewSet.as_view({"get": "retrieve"}),
        name="project-detail",
    ),
]
