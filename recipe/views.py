
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from .models import Receipe  # Assuming &quot;Receipe&quot; is the correct model name
from django.http import HttpResponse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

# Create your views here.
# def index(request):
#     receipes=Receipe.objects.all()
#     context={
#         'receipes':receipes
#     }
#     return render(request,'index.html',context)

# def create(request):
#     if request.method =="POST":
#         receipe_image = request.POST.get('receipe_image')
#         receipe_name = request.POST.get('receipe_name')
#         receipe_category=request.POST.get('receipe_category')
#         receipe_description = request.POST.get('receipe_description')
#         receipe_process=request.POST.get('receipe_process')
#         receipe_ingredients = request.POST.get('receipe_ingredients')
        
#         if receipe_image == "" or receipe_name == "" or receipe_category == "" or receipe_description == "" or receipe_process == "" or receipe_ingredients == "":
#             context={
#                 'error':'Please fill all fields'
#             }
#             return render(request,'create.html',context)
#         Receipe.objects.create(receipe_image=receipe_image,receipe_name=receipe_name,receipe_category=receipe_category,receipe_description=receipe_description,receipe_process=receipe_process,receipe_ingredients=receipe_ingredients)
#         return redirect("/")
#         # return HttpResponse("Created Successfully!")
#         # return HttpResponse(request.POST.get("title"))
#         # return HttpResponse("Created Successfully")
#     return render(request,'create.html')
class RecipeList(ListView):
    model = Receipe
    template_name = 'recipe_list.html'
    context_object_name = 'recipes'

class RecipeDetail(DetailView):
    model = Receipe
    template_name = 'recipe_detail.html'
    context_object_name = 'recipe'


class RecipeCreate(CreateView):
    model = Receipe
    template_name = 'recipe_form.html'
    fields = ['receipe_image', 'receipe_name','receipe_category','receipe_description','receipe_process' ,'receipe_ingredients']
    success_url = reverse_lazy('recipe_list')
    
class RecipeUpdate(UpdateView):
    model = Receipe
    template_name = 'recipe_update.html'
    fields = '__all__'
    success_url = reverse_lazy('recipe_list')


class RecipeDelete(DeleteView):
    model = Receipe
    template_name = 'recipe_delete.html'
    success_url = reverse_lazy('recipe_list')