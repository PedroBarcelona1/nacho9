from django.shortcuts import render , get_object_or_404,redirect
from django.contrib.auth.decorators import login_required

from .models import Person,Product
from .forms import UploadProduct

def apppage(request):
    persons = Person.objects.all()
    return render(request, 'app/app.html', {'persons': persons})

def person_detail (request, slug):
    person = get_object_or_404(Person, slug=slug)
    return render(request, 'person.html', {'person': person})

    
@login_required(login_url="/users/login/")
def products_view(request):
    product_list = Product.objects.all()[:20]

    if request.method == 'POST':
        form = UploadProduct(request.POST, request.FILES)
        if form.is_valid():
            newproduct = form.save(commit=False)
            newproduct.user = request.user  
            newproduct.save()
            return redirect('products_list')  
    else:
        form = UploadProduct()

    return render(request, 'products.html', {
        'product_list': product_list,
        'form': form
    })


