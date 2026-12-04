from django.conf import settings
from django.http import HttpResponseBadRequest, JsonResponse
from django.shortcuts import redirect, render

from .utils import generate_unique_suffix, get_directory_tree, get_extension


def organize(request):
    if request.method == 'GET':
        return render(request, 'organizer/homepage.html')
    if request.method != 'POST':
        return HttpResponseBadRequest('Method not allowed')

    uploaded_file = request.FILES.get('file')
    if uploaded_file is None:
        return HttpResponseBadRequest('No files uploaded!')

    extension = get_extension(uploaded_file.name)
    if not extension:
        return HttpResponseBadRequest('File must have an extension')

    if uploaded_file.size > settings.MAX_FILE_SIZE:
        return HttpResponseBadRequest('File exceeds the maximum upload size')

    target_directory = settings.UPLOADS_ROOT / extension
    target_directory.mkdir(parents=True, exist_ok=True)
    destination = target_directory / generate_unique_suffix(
        'file',
        uploaded_file.name,
    )

    with destination.open('wb') as target:
        for chunk in uploaded_file.chunks():
            target.write(chunk)

    return redirect('results')


def results(request):
    return render(request, 'organizer/results.html')


def list_uploads(request):
    return JsonResponse(get_directory_tree(settings.UPLOADS_ROOT))

# Create your views here.
