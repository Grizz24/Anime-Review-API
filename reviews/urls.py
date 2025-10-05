from django.urls import path
from . import views

urlpatterns = [
    # User Management
    path('users/', views.UserListCreateView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', views.UserDetailView.as_view(), name='user-detail'),

    # Review CRUD
    path('reviews/', views.ReviewListCreateView.as_view(), name='review-list-create'),
    path('reviews/<int:pk>/', views.ReviewDetailView.as_view(), name='review-detail'),

    # Movie Review Listing
    path('reviews/movie/<str:movie_title>/', views.MovieReviewListView.as_view(), name='movie-reviews'),
]
