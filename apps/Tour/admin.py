from django.contrib import admin
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied
from django.shortcuts import render
from .models import Classroom, Tour, TourScene, TourProgress, SchoolInfo, HomePageSettings, AboutPageSettings
from .widgets import KccClearableFileInput

admin.site.site_header = "KCC Admin Portal"
admin.site.site_title = "KCC Admin"
admin.site.index_title = "Management Dashboard"

try:
    admin.site.unregister(Group)
except admin.sites.NotRegistered:
    pass

@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'updated_at')
    change_list_template = 'admin/classroom_change_list.html'
    search_fields = ('name', 'description')
    actions = None 
    fields = ('name', 'description', 'status') 

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name == 'description':
            kwargs['help_text'] = (
                'Shown on the public room card and inside the 360° tour. '
                'Use it to tell rooms apart (e.g. "Second floor, old building").'
            )
        return super().formfield_for_dbfield(db_field, request, **kwargs)

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.owner = request.user 
            obj.status = 'published'
        super().save_model(request, obj, form, change)

class TourSceneInline(admin.StackedInline):
    model = TourScene
    extra = 0
    fields = ('is_published', 'image_file', 'model_file')
    verbose_name = 'scene'
    verbose_name_plural = 'scenes'
    template = 'admin/edit_inline/scenes.html'

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name == 'image_file':
            widget = KccClearableFileInput()
            widget.show_filename = False
            widget.clear_checkbox_label = 'Remove image'
            kwargs['widget'] = widget
        elif db_field.name == 'model_file':
            widget = KccClearableFileInput()
            widget.clear_checkbox_label = 'Remove model'
            kwargs['widget'] = widget
        return super().formfield_for_dbfield(db_field, request, **kwargs)


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ('title', 'classroom', 'is_published', 'updated_at')
    search_fields = ('title', 'classroom__name')
    actions = None
    inlines = [TourSceneInline]
    fields = ('classroom', 'is_published')

    def save_model(self, request, obj, form, change):
        # The title field is no longer shown. New tours use the room name so
        # lists and scene labels still have a readable name.
        if not obj.title:
            obj.title = obj.classroom.name
        super().save_model(request, obj, form, change)

@admin.register(TourProgress)
class TourProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'tour', 'last_viewed_at', 'completed')
    search_fields = ('user__username', 'tour__title')
    actions = None 

@admin.register(SchoolInfo)
class SchoolInfoAdmin(admin.ModelAdmin):
    list_display = ('title', 'updated_at')
    change_list_template = 'admin/schoolinfo_change_list.html'
    search_fields = ('title', 'content')
    actions = None 

    def changelist_view(self, request, extra_context=None):
        """Open the About School page editor instead of a plain list."""
        if not self.has_view_or_change_permission(request):
            raise PermissionDenied
        settings, created = AboutPageSettings.objects.get_or_create(id=1)
        context = {
            **self.admin_site.each_context(request),
            'title': 'About School',
            'settings': settings,
            'school_info': SchoolInfo.objects.first(),
            'opts': self.model._meta,
        }
        if extra_context:
            context.update(extra_context)
        return render(request, 'admin/about_editor.html', context)

@admin.register(HomePageSettings)
class HomePageSettingsAdmin(admin.ModelAdmin):
    list_display = ('__str__',)
    actions = None 

    def has_add_permission(self, request):
        if self.model.objects.count() >= 1:
            return False
        return True