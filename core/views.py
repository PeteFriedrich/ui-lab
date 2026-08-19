from django.shortcuts import render


def index(request):
    context = {}
    return render(request, "core/index.html", context)


def layouts(request):
    context = {}
    return render(request, "core/layouts.html", context)
