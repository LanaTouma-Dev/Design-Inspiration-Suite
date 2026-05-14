from rest_framework import serializers
from .models import Collection, SavedPalette, SavedMoodboard


class SavedPaletteSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavedPalette
        fields = '__all__'


class SavedMoodboardSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavedMoodboard
        fields = '__all__'


class CollectionSerializer(serializers.ModelSerializer):
    palettes = SavedPaletteSerializer(many=True, read_only=True)
    moodboards = SavedMoodboardSerializer(many=True, read_only=True)
    palette_count = serializers.SerializerMethodField()
    moodboard_count = serializers.SerializerMethodField()

    class Meta:
        model = Collection
        fields = '__all__'

    def get_palette_count(self, obj):
        return obj.palettes.count()

    def get_moodboard_count(self, obj):
        return obj.moodboards.count()


class CollectionListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for listing collections (no nested items)."""
    palette_count = serializers.SerializerMethodField()
    moodboard_count = serializers.SerializerMethodField()

    class Meta:
        model = Collection
        fields = ['id', 'name', 'description', 'created_at', 'updated_at', 'palette_count', 'moodboard_count']

    def get_palette_count(self, obj):
        return obj.palettes.count()

    def get_moodboard_count(self, obj):
        return obj.moodboards.count()
