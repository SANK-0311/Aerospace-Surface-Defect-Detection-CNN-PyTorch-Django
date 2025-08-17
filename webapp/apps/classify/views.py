

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import UploadForm
from .models import InferenceJob
from .services.model_runtime import predict_pil_image
from django.conf import settings
from PIL import Image

@login_required
def upload_view(request):
    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            f = form.cleaned_data["image"]
            job = InferenceJob.objects.create(user=request.user, image=f)

            # Open PIL and run stub prediction
            full_path = (settings.MEDIA_ROOT / job.image.name).resolve()
            img = Image.open(full_path).convert("RGB")
            res = predict_pil_image(img)

            job.pred_class = res["label"]
            job.confidence = res["confidence"]
            job.model_version = res["model_version"]
            job.save()
            return redirect("classify:result", pk=job.pk)
    else:
        form = UploadForm()
    return render(request, "classify/upload.html", {"form": form})

@login_required
def result_view(request, pk):
    job = get_object_or_404(InferenceJob, pk=pk, user=request.user)
    return render(request, "classify/result.html", {"job": job})

@login_required
def history_view(request):
    jobs = InferenceJob.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "classify/history.html", {"jobs": jobs})