from django.urls import path
from . import views


urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("create/", views.create_ticket, name="create_ticket"),
    path("<int:ticket_id>/", views.ticket_detail, name="ticket_detail"),
    path("<int:ticket_id>/update/", views.update_ticket,name="update_ticket"),
    path("api/", views.ticket_api, name="ticket_api"),
]