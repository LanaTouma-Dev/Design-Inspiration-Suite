from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Collection, SavedPalette, SavedMoodboard
from .serializers import (
    CollectionSerializer, CollectionListSerializer,
    SavedPaletteSerializer, SavedMoodboardSerializer
)
from .services import generate_palette, generate_moodboard


class GeneratePaletteView(APIView):
    def post(self, request):
        vibe = request.data.get('vibe', '').strip()
        if not vibe:
            return Response({'error': 'vibe is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            result = generate_palette(vibe)
            result['vibe_input'] = vibe
            return Response(result)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class GenerateMoodboardView(APIView):
    def post(self, request):
        vibe = request.data.get('vibe', '').strip()
        if not vibe:
            return Response({'error': 'vibe is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            result = generate_moodboard(vibe)
            result['vibe_input'] = vibe
            return Response(result)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class CollectionListCreateView(APIView):
    def get(self, request):
        collections = Collection.objects.all()
        serializer = CollectionListSerializer(collections, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CollectionListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CollectionDetailView(APIView):
    def get_object(self, pk):
        try:
            return Collection.objects.get(pk=pk)
        except Collection.DoesNotExist:
            return None

    def get(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CollectionSerializer(obj)
        return Response(serializer.data)

    def patch(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CollectionListSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
        obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class SavePaletteView(APIView):
    def post(self, request, pk):
        try:
            collection = Collection.objects.get(pk=pk)
        except Collection.DoesNotExist:
            return Response({'error': 'Collection not found'}, status=status.HTTP_404_NOT_FOUND)

        data = {**request.data, 'collection': collection.id}
        serializer = SavedPaletteSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SaveMoodboardView(APIView):
    def post(self, request, pk):
        try:
            collection = Collection.objects.get(pk=pk)
        except Collection.DoesNotExist:
            return Response({'error': 'Collection not found'}, status=status.HTTP_404_NOT_FOUND)

        data = {**request.data, 'collection': collection.id}
        serializer = SavedMoodboardSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DeletePaletteView(APIView):
    def delete(self, request, pk):
        try:
            obj = SavedPalette.objects.get(pk=pk)
            obj.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except SavedPalette.DoesNotExist:
            return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)


class DeleteMoodboardView(APIView):
    def delete(self, request, pk):
        try:
            obj = SavedMoodboard.objects.get(pk=pk)
            obj.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except SavedMoodboard.DoesNotExist:
            return Response({'error': 'Not found'}, status=status.HTTP_404_NOT_FOUND)
