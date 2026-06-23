from django.shortcuts import *
from django.db.models import *
from . models import *
from . forms import *
# Create your views here.

def InsertEdit(request,pk=None):
    instance=get_object_or_404(MenuItem,id=pk) if pk else None
    if request.method=="POST":
        form=MenuForm(request.POST,instance=instance)
        if form.is_valid():
            form.save()
            return redirect("allitems")
    else:
        form=MenuForm(instance=instance)
        return render(request,"InsertEdit.html",{'form':form})
    
def DeleteItem(request,pk):
    item=get_object_or_404(MenuItem,id=pk)
    if request.method=="POST":
        item.delete()
        return redirect("allitems")
    else:
        return render(request,"ConfirmDelete.html",{'item':item})
def AllItems(request):
    items=MenuItem.objects.all()
    query=request.GET.get("query",'')
    check_val=request.GET.get("check",'')
    categories=Category.objects.all()
    category=request.GET.get("category",'')

    if query:
        items=items.filter(Q(name__icontains=query)| Q(description__icontains=query))
    if check_val:
        type_bool=(check_val == 'true')
        items=items.filter(is_veg=type_bool)
    if category:
        items=items.filter(category__name=category)
    
    context={
        'items':items,
        'query':query,
        'type':type,
        'selected_category':category,
        'category':categories
    }
    return render(request,"AllItems.html",context)