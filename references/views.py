from django.shortcuts import render, redirect, get_object_or_404
from .models import Reference
from .forms import ReferenceForm

# Home page (landing)
def home(request):
    return render(request, 'references/home.html')

# View all references
def view_references(request):
    references = Reference.objects.all()
    return render(request, 'references/view_reference.html', {'references': references})

# Add reference
def add_reference(request):
    if request.method == 'POST':
        form = ReferenceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('view_references')
    else:
        form = ReferenceForm()
    return render(request, 'references/add_reference.html', {'form': form})

# Update reference
def update_reference(request, pk):
    reference = get_object_or_404(Reference, pk=pk)
    if request.method == 'POST':
        form = ReferenceForm(request.POST, request.FILES, instance=reference)
        if form.is_valid():
            form.save()
            return redirect('view_references')
    else:
        form = ReferenceForm(instance=reference)
    return render(request, 'references/update_reference.html', {'form': form})

# Delete reference
def delete_reference(request, pk):
    reference = get_object_or_404(Reference, pk=pk)
    if request.method == 'POST':
        reference.delete()
        return redirect('view_references')
    return render(request, 'references/delete_reference.html', {'reference': reference})
