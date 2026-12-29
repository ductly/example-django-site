from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import EntryForm
from .models import Entry


def index(request):
    form = EntryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Thanks for signing!")
        return redirect("guestbook:index")

    return render(
        request,
        "guestbook/index.html",
        {"form": form, "entries": Entry.objects.all()[:50], "host": request.get_host()},
    )
