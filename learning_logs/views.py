from django.shortcuts import render


def index(request):
    """The home page for Learning Log."""
    return render(request, 'learning_logs/index.html')


def about(request):
    """Display information about Learning Log."""
    return render(request, 'learning_logs/about.html')