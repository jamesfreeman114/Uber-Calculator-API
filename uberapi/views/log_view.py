from django.http import HttpResponseServerError
from rest_framework import serializers, status
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet
from uberapi.models import Log


class LogView(ViewSet):
    """Log view set"""
    def list(self, request):
        """Handle GET requests for all items

        Returns:
            Response -- JSON serialized array
        """
        try:
            logs = Log.objects.all()
            serializer = LogSerializer(logs, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as ex:
            return HttpResponseServerError(ex)


class LogSerializer(serializers.ModelSerializer):
    """JSON serializer"""

    class Meta:
        model = Log
        fields = ('id', 'user', 'fare', 'promotions', 'tips', 'mileage', 'gas_price', 'mpg', 'hours', 'rides')