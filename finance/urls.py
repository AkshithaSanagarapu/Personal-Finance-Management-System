from django.urls import path
from .views import session, auth, transactions, budgets, insights, report, preferences, daily_forecast
urlpatterns = [path('api/session/', session), path('api/auth/<str:action>/', auth), path('api/transactions/', transactions), path('api/transactions/<int:pk>/', transactions), path('api/budgets/', budgets), path('api/budgets/<int:pk>/', budgets), path('api/insights/', insights), path('api/report/', report)]
urlpatterns += [path('api/preferences/', preferences), path('api/daily-forecast/', daily_forecast)]
