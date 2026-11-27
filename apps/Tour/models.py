from django.db import models
from django.contrib.auth.models import User

class Classroom(models.Model):
    VISIBILITY_CHOICES = [('private', 'Private'), ('public', 'Public')]
    STATUS_CHOICES = [('draft', 'Draft'), ('published', 'Published')]
    
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='published')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    @property
    def preview_scene(self):
        """First published scene with a panorama, used as the room thumbnail."""
        for tour in self.tours.all():
            if not tour.is_published:
                continue
            for scene in tour.scenes.all():
                if scene.is_published and scene.image_file:
                    return scene
        return None

    @property
    def playable_tour(self):
        """First published tour that has a published scene with a panorama.

        Mirrors the checks in ``view_room`` so a room card is only clickable
        when the tour can actually be displayed.
        """
        for tour in self.tours.all():
            if not tour.is_published:
                continue
            for scene in tour.scenes.all():
                if scene.is_published and scene.image_file:
                    return tour
        return None

class Tour(models.Model):
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='tours')
    title = models.CharField(max_length=200)
    is_published = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Tour'
        verbose_name_plural = 'Tours & Scenes'

    @property
    def scene_count(self):
        return self.scenes.count()

    def __str__(self):
        return self.title

class TourScene(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='scenes')
    title = models.CharField(max_length=200, blank=True, null=True) 
    description = models.TextField(blank=True, null=True)
    is_published = models.BooleanField(default=False, help_text="Check to publish this specific scene.")
    image_file = models.ImageField(upload_to='scenes/', max_length=255, blank=True, null=True)
    model_file = models.FileField(upload_to='models/', max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Scene titles follow their tour so the tour page and lists stay in sync.
        if self.tour_id:
            self.title = self.tour.title
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title or f"Scene for {self.tour.title}"

class TourProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE)
    last_viewed_at = models.DateTimeField(auto_now=True)
    completed = models.BooleanField(default=False)

class SchoolInfo(models.Model):
    title = models.CharField(max_length=200, default="About Kabankalan Catholic College")
    content = models.TextField(help_text="Enter the mission, vision, and history here.")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

# Homepage text + design settings (single row, edited from the admin dashboard)
class HomePageSettings(models.Model):
    title_line_1 = models.CharField(max_length=100, default="STEP INSIDE")
    title_line_2 = models.CharField(max_length=100, default="KCC DIGITAL")
    title_line_3 = models.CharField(max_length=100, default="ROOMS.")
    highlight_color = models.CharField(max_length=7, default="#F2A900")
    description = models.TextField(default="Immerse yourself in our interactive 360° learning environments...")
    background_image = models.ImageField(upload_to='home_bg/', blank=True, null=True)
    
    # NEW: Store the custom text boxes as JSON
    custom_elements = models.JSONField(default=list, blank=True, help_text="Stores custom text and images")

    def __str__(self):
        return "Homepage Settings"


# About page text + design settings (single row, edited from the admin About editor)
class AboutPageSettings(models.Model):
    heading = models.CharField(max_length=100, default="About")
    subheading = models.CharField(max_length=200, default="Kabankalan Catholic College.")
    background_image = models.ImageField(upload_to='about_bg/', blank=True, null=True)
    custom_elements = models.JSONField(default=list, blank=True, help_text="Stores custom text and images")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "About Page Settings"