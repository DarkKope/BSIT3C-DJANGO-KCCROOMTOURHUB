from django.shortcuts import render, get_object_or_404
from django.contrib import admin
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Classroom, Tour, TourScene, SchoolInfo, HomePageSettings, AboutPageSettings
import json

def custom_admin_index(request):
    settings, created = HomePageSettings.objects.get_or_create(id=1)
    context = admin.site.each_context(request)
    context.update({'settings': settings})
    return render(request, 'admin/index.html', context)

@staff_member_required
@require_POST
def save_home_page_settings(request):
    try:
        data = json.loads(request.body or '{}')
    except (TypeError, ValueError):
        return JsonResponse({'status': 'error', 'message': 'Invalid request data.'}, status=400)

    if not isinstance(data, dict):
        return JsonResponse({'status': 'error', 'message': 'Invalid request data.'}, status=400)

    settings, created = HomePageSettings.objects.get_or_create(id=1)

    # Save main text
    for field in ('title_line_1', 'title_line_2', 'title_line_3', 'description'):
        if field in data:
            setattr(settings, field, data[field])

    # Save custom elements (text boxes, images)
    if 'custom_elements' in data:
        settings.custom_elements = data['custom_elements']

    settings.save()
    return JsonResponse({'status': 'success'})

@staff_member_required
@require_POST
def save_about_page_settings(request):
    try:
        data = json.loads(request.body or '{}')
    except (TypeError, ValueError):
        return JsonResponse({'status': 'error', 'message': 'Invalid request data.'}, status=400)

    if not isinstance(data, dict):
        return JsonResponse({'status': 'error', 'message': 'Invalid request data.'}, status=400)

    settings, created = AboutPageSettings.objects.get_or_create(id=1)

    for field in ('heading', 'subheading'):
        if field in data and isinstance(data[field], str):
            setattr(settings, field, data[field].strip())

    if 'custom_elements' in data:
        elements = data['custom_elements']
        if not isinstance(elements, list):
            return JsonResponse({'status': 'error', 'message': 'Invalid design data.'}, status=400)
        settings.custom_elements = elements

    settings.save()

    # The About body lives in the existing SchoolInfo record so no data is lost.
    info = SchoolInfo.objects.first()
    if info is None:
        info = SchoolInfo()
    if 'info_title' in data and isinstance(data['info_title'], str):
        info.title = data['info_title'].strip() or 'About Kabankalan Catholic College'
    if 'info_content' in data and isinstance(data['info_content'], str):
        info.content = data['info_content']
    info.save()

    return JsonResponse({'status': 'success'})

def landing_page(request):
    return render(request, 'landing.html')

def dashboard(request):
    settings, created = HomePageSettings.objects.get_or_create(id=1)
    return render(request, 'dashboard.html', {'settings': settings})

def rooms_page(request):
    classrooms = (
        Classroom.objects.filter(status='published')
        .prefetch_related('tours__scenes')
        .order_by('name')
    )
    return render(request, 'rooms.html', {'classrooms': classrooms})

def about_page(request):
    settings, created = AboutPageSettings.objects.get_or_create(id=1)
    school_info = SchoolInfo.objects.first()
    return render(request, 'about.html', {'settings': settings, 'school_info': school_info})

def view_room(request, tour_id):
    tour = get_object_or_404(
        Tour.objects.select_related('classroom'),
        id=tour_id,
        is_published=True,
        classroom__status='published',
    )

    scenes = tour.scenes.order_by('id')

    # Prefer an explicitly requested scene (used by the in-tour room map),
    # otherwise fall back to the first scene that actually has a panorama.
    scene = None
    requested_scene = request.GET.get('scene')
    if requested_scene:
        scene = scenes.filter(id=requested_scene, is_published=True).first()
    if scene is None:
        scene = (
            scenes.filter(is_published=True).exclude(image_file='').first()
            or scenes.filter(is_published=True).first()
            or scenes.first()
        )

    all_scenes = (
        TourScene.objects
        .filter(tour__is_published=True, tour__classroom__status='published')
        .select_related('tour__classroom')
        .order_by('tour__classroom_id', 'tour_id', 'id')
    )

    return render(request, 'tour_view.html', {
        'tour': tour,
        'scene': scene,
        'all_scenes': all_scenes,
    })