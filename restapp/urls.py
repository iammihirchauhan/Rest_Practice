from django.urls import path
from .views import (
    RegisterView,
    LoginView,
    ProfileView,
    BlogListCreateView,
    BlogDetailView,
    BlogCommentListCreateView,
    CommentDetailView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("blogs/", BlogListCreateView.as_view(), name="blogs"),
    path("blogs/<int:pk>/", BlogDetailView.as_view(), name="blog-detail"),
    path(
        "blogs/<int:blog_id>/comments/",
        BlogCommentListCreateView.as_view(),
        name="blog-comments",
    ),
    path("comments/<int:pk>/", CommentDetailView.as_view(), name="comments-detail"),
]
