from django.urls import path
from . import views

urlpatterns = [

    # Home
    path('', views.home, name='home'),

    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path("accounts/login/", views.user_login),
    path('logout/', views.user_logout, name='logout'),

    # Categories
    path('categories/', views.category_list, name='categories'),

    # Quiz
    path('quiz/<int:category_id>/', views.start_quiz, name='start_quiz'),

    # History
    path('history/', views.history, name='history'),

    # Leaderboard
    path('leaderboard/', views.leaderboard, name='leaderboard'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Profile
    path("profile/", views.profile, name="profile"),


    path( 'certificate/<int:result_id>/',
    views.download_certificate,
    name='download_certificate'
),
                                                                    
]