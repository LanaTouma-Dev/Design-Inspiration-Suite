from django.urls import path
from . import views

urlpatterns = [
    # Generation
    path('generate/palette/', views.GeneratePaletteView.as_view(), name='generate-palette'),
    path('generate/moodboard/', views.GenerateMoodboardView.as_view(), name='generate-moodboard'),

    # Collections CRUD
    path('collections/', views.CollectionListCreateView.as_view(), name='collections'),
    path('collections/<int:pk>/', views.CollectionDetailView.as_view(), name='collection-detail'),

    # Save to collection
    path('collections/<int:pk>/save-palette/', views.SavePaletteView.as_view(), name='save-palette'),
    path('collections/<int:pk>/save-moodboard/', views.SaveMoodboardView.as_view(), name='save-moodboard'),

    # Delete saved items
    path('palettes/<int:pk>/', views.DeletePaletteView.as_view(), name='delete-palette'),
    path('moodboards/<int:pk>/', views.DeleteMoodboardView.as_view(), name='delete-moodboard'),
]
