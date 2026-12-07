from django.shortcuts import redirect, render

from .models import Recado


def muro_view(request):
    if request.method == "POST":
        autor = (request.POST.get("autor") or "").strip() or "Anónimo"
        texto = (request.POST.get("texto") or "").strip()
        if texto:
            Recado.objects.create(autor=autor[:40], texto=texto[:140])
        return redirect("muro")

    recados = Recado.objects.all()
    return render(request, "muro.html", {"recados": recados})