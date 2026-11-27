from django.shortcuts import render,redirect
from .models import Shopkeeper
from products.models import Product,Size,CustomerProfile,Shopkeeper
from django.shortcuts import get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from products .models import Order
from django.db.models import Sum
from django.http import HttpResponse

# Create your views here.

def shopkeeper_sign_or_login(request):
    return render(request,'signin_or_login_shopkeeper.html')

def shopkeeper_sign(request):
    if request.method=='POST':
        Sname=request.POST.get('ShopName','').strip()
        Ownername=request.POST.get('Ownername','').strip()
        gender=request.POST.get('gender','').strip()
        Shopaddress=request.POST.get('Shopaddress','').strip()
        email=request.POST.get('email','').strip()
        password=request.POST.get('password','').strip()
        Shopkeeper.objects.create(
            Sname=Sname,
            Ownername=Ownername,
            gender=gender,
            Shopaddress=Shopaddress,
            email=email,
            password=password,
        )   
        if not Sname or not Ownername or not email or not password:
                return HttpResponse("Please fill all required fields")
        return render(request,'shopkeeper_login.html')
    return render(request,'shopkeeper_signin.html') 

def shopkeeper_login(request):
    if request.method=='POST':
        email=request.POST.get('email','').strip()       
        password=request.POST.get('password','').strip()
        obj=Shopkeeper.objects.get(email=email,password=password)
        products=Product.objects.filter(shopkeeper=obj.shopkeeper_id).all()
        return render(request,'shopkeeper_dashboard.html',{'shopkeeper':obj,'products':products})      
    return render(request,'shopkeeper_login.html',{'error':'Customer not found'})


def shopkeeper_add(request, id):
    shopkeeper = get_object_or_404(Shopkeeper,shopkeeper_id=id)   
    sizes = Size.objects.all()
    if request.method == 'POST':
        product = Product(
            products_name=request.POST.get('products_name'),
            products_desc=request.POST.get('products_desc'),
            products_image=request.FILES.get('products_image'),
            back_image=request.FILES.get('back_image'),
            side_image=request.FILES.get('side_image'),
            zoom_image=request.FILES.get('zoom_image'),
            products_price=request.POST.get('products_price'),
            category=request.POST.get('category'),
            shopkeeper=shopkeeper
        )
        product.save()
        selected_sizes = request.POST.getlist('size')
        for s in selected_sizes:
            size_obj = Size.objects.get(id=s)
            product.size.add(size_obj)
        return redirect('shopkeeper_dashboard', id=id)
    return render(request, 'shopkeeper_add.html', {'size': sizes,'shopkeeper': shopkeeper})


def shopkeeper_update(request,id,products_id):  
    shopkeeper= Shopkeeper.objects.get(shopkeeper_id=id)
    products=shopkeeper.products.get(products_id=products_id,shopkeeper=shopkeeper)
    size=Size.objects.all()   
    if request.method == 'POST':
        products.products_name = request.POST.get('products_name')
        products.products_desc = request.POST.get('products_desc')
        products.products_price = request.POST.get('products_price')
        products.category = request.POST.get('category')
        if request.FILES.get('products_image'):
            products.products_image = request.FILES.get('products_image')
        if request.FILES.get('back_image'):
            products.back_image = request.FILES.get('back_image')
        if request.FILES.get('side_image'):
            products.side_image = request.FILES.get('side_image')
        if request.FILES.get('zoom_image'):
            products.zoom_image = request.FILES.get('zoom_image')
        products.save()
        selected_sizes = request.POST.getlist('size')
        products.size.set(selected_sizes)
        return redirect('shopkeeper_dashboard', id=id)
    return render(request,'shopkeeper_update.html',{'products': products,'size': size,'shopkeeper':shopkeeper})

def shopkeeper_dashboard(request, id):
    shopkeeper = get_object_or_404(Shopkeeper,shopkeeper_id=id)
    products = Product.objects.filter(shopkeeper=shopkeeper)
    orders = Order.objects.filter(product__shopkeeper=shopkeeper).select_related('product', 'user').order_by('-created_at')
    total_products = products.count()
    total_orders = orders.count()
    total_customers = orders.exclude(user__isnull=True).values('user').distinct().count()
    total_revenue = orders.filter(payment_status__iexact='successful').aggregate(total=Sum('total_price'))['total'] or 0
    recent_orders = orders[:5]
    context = {
        'shopkeeper': shopkeeper,
        'products': products,
        'orders': orders,
        'recent_orders': recent_orders,
        'total_products': total_products,
        'total_orders': total_orders,
        'total_customers': total_customers,
        'total_revenue': total_revenue,
    }
    return render(request,'shopkeeper_dashboard.html',context)


def shopkeeper_product(request,id):
    shopkeeper=Shopkeeper.objects.get(shopkeeper_id=id)
    products=Product.objects.filter(shopkeeper=shopkeeper.shopkeeper_id)
    size=Size.objects.all()
    return render(request,'shopkeeper_product.html',{'products': products,'shopkeeper':shopkeeper,'size':size})


def delete_product(request,id):
    products = get_object_or_404(Product, products_id=id)
    shopkeeper = products.shopkeeper.shopkeeper_id
    products.delete()
    return redirect('shopkeeper_product', id=shopkeeper)
