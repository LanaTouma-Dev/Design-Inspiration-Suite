from django.db import models


class Collection(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


class SavedPalette(models.Model):
    collection = models.ForeignKey(Collection, related_name='palettes', on_delete=models.CASCADE)
    vibe_input = models.TextField()
    palette_name = models.CharField(max_length=200)
    colors = models.JSONField()           # list of {name, hex, role}
    typography = models.JSONField()       # {heading, body, accent}
    mood_keywords = models.JSONField()    # list of strings
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.palette_name} in {self.collection.name}'

    class Meta:
        ordering = ['-created_at']


class SavedMoodboard(models.Model):
    collection = models.ForeignKey(Collection, related_name='moodboards', on_delete=models.CASCADE)
    vibe_input = models.TextField()
    title = models.CharField(max_length=200)
    colors = models.JSONField()           # list of {name, hex, role}
    typography = models.JSONField()       # {heading, body, accent}
    mood_keywords = models.JSONField()    # list of strings
    description = models.TextField()
    images = models.JSONField()           # list of {url, alt, photographer, source_url}
    layout_suggestions = models.JSONField(default=list)  # list of strings
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.title} in {self.collection.name}'

    class Meta:
        ordering = ['-created_at']
