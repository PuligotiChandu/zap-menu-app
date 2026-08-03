from rest_framework.views import APIView
from rest_framework.response import Response
from .models import MenuItem
from .serializers import MenuItemSerializer


class MenuListView(APIView):
    """GET /api/menu/ — returns all menu items."""

    def get(self, request):
        items = MenuItem.objects.all()
        serializer = MenuItemSerializer(items, many=True)
        return Response({
            'count': items.count(),
            'results': serializer.data,
        })
