import os
import cv2
from django.shortcuts import render
from django.conf import settings
from django.core.files.storage import FileSystemStorage

def upload_image(request):
    context = {}

    if request.method == "POST":
        image = request.FILES['image']
        quality = request.POST.get('quality')

        fs = FileSystemStorage()
        filename = fs.save(image.name, image)
        uploaded_path = os.path.join(settings.MEDIA_ROOT, filename)

        img = cv2.imread(uploaded_path)

        height, width = img.shape[:2]

        if quality == "normal":
            scale = 1.0
        elif quality == "medium":
            scale = 0.5
        elif quality == "low":
            scale = 0.25
        else:
            scale = 1.0

        new_width = int(width * scale)
        new_height = int(height * scale)

        resized = cv2.resize(img, (new_width, new_height))

        name, ext = os.path.splitext(filename)
        new_filename = f"{name}_{quality}{ext}"
        compressed_path = os.path.join(settings.MEDIA_ROOT, new_filename)

        cv2.imwrite(compressed_path, resized)

        context['compressed_image'] = settings.MEDIA_URL + new_filename

    return render(request, 'upload.html', context)
