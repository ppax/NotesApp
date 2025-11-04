from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Notebook(models.Model):
    """A collection of topic pages"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notebooks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_public = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'notebooks'
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.title} - {self.user.username}"


class Topic(models.Model):
    """A page within a notebook with canvas-based content"""
    notebook = models.ForeignKey(Notebook, on_delete=models.CASCADE, related_name='topics')
    title = models.CharField(max_length=200)
    canvas_data = models.JSONField(default=dict, blank=True)  # Stores canvas configuration
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'topics'
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.title} ({self.notebook.title})"


class Tag(models.Model):
    """Tags for organizing topics"""
    name = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'tags'
        ordering = ['name']

    def __str__(self):
        return self.name


class TopicTag(models.Model):
    """Many-to-many relationship between topics and tags"""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='topic_tags')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='tagged_topics')
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'topic_tags'
        unique_together = ('topic', 'tag')

    def __str__(self):
        return f"{self.topic.title} - {self.tag.name}"


class ContentItem(models.Model):
    """Individual content items on a topic's canvas"""
    CONTENT_TYPES = [
        ('text', 'Text'),
        ('image', 'Image'),
        ('video', 'Video'),
        ('link', 'External Link'),
        ('topic_link', 'Internal Topic Link'),
    ]

    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='content_items')
    content_type = models.CharField(max_length=20, choices=CONTENT_TYPES)
    content = models.TextField()  # Actual content or URL
    linked_topic = models.ForeignKey(Topic, null=True, blank=True, on_delete=models.SET_NULL, related_name='linked_from')
    
    # Position and size on canvas
    position_x = models.IntegerField(default=0)
    position_y = models.IntegerField(default=0)
    width = models.IntegerField(default=200)
    height = models.IntegerField(default=100)
    
    # Style and configuration
    style_data = models.JSONField(default=dict, blank=True)  # Colors, fonts, etc.
    z_index = models.IntegerField(default=0)  # Layering
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'content_items'
        ordering = ['z_index', '-created_at']

    def __str__(self):
        return f"{self.content_type} on {self.topic.title}"


class NotebookPermission(models.Model):
    """User permissions for notebooks"""
    PERMISSION_LEVELS = [
        ('view', 'View Only'),
        ('edit', 'Can Edit'),
        ('admin', 'Administrator'),
    ]

    notebook = models.ForeignKey(Notebook, on_delete=models.CASCADE, related_name='permissions')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notebook_permissions')
    permission_level = models.CharField(max_length=10, choices=PERMISSION_LEVELS, default='view')
    granted_at = models.DateTimeField(default=timezone.now)
    granted_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='granted_permissions')

    class Meta:
        db_table = 'notebook_permissions'
        unique_together = ('notebook', 'user')

    def __str__(self):
        return f"{self.user.username} - {self.notebook.title} ({self.permission_level})"


class MediaFile(models.Model):
    """Uploaded media files (images, videos, etc.)"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='media_files')
    file = models.FileField(upload_to='uploads/%Y/%m/%d/')
    file_type = models.CharField(max_length=50)  # MIME type
    original_filename = models.CharField(max_length=255)
    file_size = models.IntegerField()  # Size in bytes
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'media_files'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.original_filename} ({self.user.username})"
