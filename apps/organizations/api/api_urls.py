from django.urls import path

from OrganizationView import OrganizationListView

urlpatterns = [
    path('organizations/', OrganizationListView.as_view(), name='organization-list'),
]