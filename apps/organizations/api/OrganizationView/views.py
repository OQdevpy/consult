from rest_framework.generics import ListAPIView

from rest_framework.permissions import IsAuthenticated


from apps.organizations.models import Organization

class OrganizationListView(ListAPIView):
    pass