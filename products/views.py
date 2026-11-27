from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import User,Product,Size,Order
from django.contrib.auth.models import User
from django.db import transaction
from .models import CustomerProfile
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
import razorpay
from django.conf import settings
from decimal import Decimal
from django.template.loader import render_to_string
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import check_password
from django.contrib.auth import authenticate, login as auth_login
import xhtml2pdf.pisa as pisa

from .models import Order


# Create your views here.
def home(request):
    return render(request,'navbar.html')

def customer_sign_or_login(request):
    return render(request,'customer_sign_or_login.html')

def signin(request):
    if request.method=='POST':
        Fname=request.POST.get('Firstname')
        Lname=request.POST.get('Lastname')
        username=request.POST.get('username')
        gender=request.POST.get('gender')
        address=request.POST.get('address')
        email=request.POST.get('email')
        if not email.endswith('@gmail.com'):            
            messages.error(request, "email invaile")
        else:
            print('email is done')
            password=request.POST.get('password')
            if not len(password) >= 8 and len(password) <= 12:
                messages.error(request, "Passwords should be at least 8-12 characters long for strong security ")
            else:
                print('email is done')
            with transaction.atomic():
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    first_name=Fname,
                    last_name=Lname,
                    password=password
                )

                CustomerProfile.objects.create(
                    user=user,
                    gender=gender,
                    address=address
                )
                return redirect('login')
    return render(request,'singin.html')    

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('Password', '')
        customer_object = authenticate(
            request,
            username=username,
            password=password
        )
        if customer_object is not None:
            auth_login(request, customer_object)
            return redirect('product')
        messages.error(request, 'Invalid username or password.')
        return render(request, 'login.html')
    return render(request, 'login.html')


def Product_view(request,):
    Products_obj=Product.objects.all()
    return render(request,'Products.html',{'products_obj':Products_obj})



def product_detail(request, id):
    product = get_object_or_404(Product, products_id=id)
    selected_size = request.POST.get('size')
    quantity = request.POST.get('counters')
    return render(request, 'imageInfo.html', {
            'product': product
        })
    
def add_to_cart(request,id):
    product = get_object_or_404(Product, products_id=id)
    if request.method == "POST":
        size_id = request.POST.get('size')
        if not size_id:
            messages.error(request, "Please select a size.")
            return redirect('product_detail', id=id)
        print(size_id) 
        card=request.session.get('card',[])
        if product.products_id not in card:
            card.append(product.products_id)
        request.session['card']=card
        return render(request, 'imageInfo.html', {'product': product})
    return render(request,'Products.html', {'product':product})

def cart(request):
    card=request.session.get('card')
    if card:
        Product_obj=Product.objects.filter(products_id__in=card)   
        try:
            if Product_obj.exists():
                selected_size = request.POST.get('size')
                return render(request,'card.html',{'Product_obj':Product_obj})
        except TypeError:
            messages.error(request,'Card is empty')
            return render (request,'card.html')
    else:
        messages.error(request,'Card is empty')
        return render (request,'card.html')


def search(request):
    query=request.GET.get('query')
    if query:
        product=Product.objects.filter(products_name__icontains=query)
    else:
        product=Product.objects.all()
    return render(request,'search.html',{'product': product,'query': query})


def female(request):
    product_obj=Product.objects.filter(category='Female')
    return render(request,'Female product.html',{'product_obj':product_obj})


def male(request):
    product_obj=Product.objects.filter(category='Male')
    return render(request,'male product.html',{'product_obj':product_obj})


def kid(request):
    product_obj=Product.objects.filter(category='Kid')
    return render(request,'kid product.html',{'product_obj':product_obj})

@login_required
def buy(request, id):
    product = get_object_or_404(Product, products_id=id)
    if request.method != "POST":
        return redirect("product_detail", id=id)

    size_id = request.POST.get("size")

    if not size_id:
        messages.error(request, "Please select a size.")
        return redirect("product_detail", id=id)

    quantity = int(request.POST.get('counters', 1))

    size = get_object_or_404(Size, id=size_id)
    price = Decimal(str(product.products_price))
    if price < 2500:
        gst_amt = price * Decimal("0.05")
    else:
        gst_amt = price * Decimal("0.10")

    delivery_charges = (
        Decimal("0") if price < 1000 else Decimal("100")
    )
    quantity_amount=price*quantity
    total =( quantity_amount + gst_amt + delivery_charges)
    amount_in_paise = int(total * 100)
    client = razorpay.Client(
        auth=(
            settings.RAZORPAY_KEY_ID,
            settings.RAZORPAY_KEY_SECRET,
        )
    )

    razorpay_order = client.order.create({
        "amount": amount_in_paise,
        "currency": "INR",
        "payment_capture": 1,
    })

    order = Order.objects.create(
        user=request.user,
        product=product,
        quantity=1,
        total_price=total,
        razorpay_order_id=razorpay_order["id"],
    )
    return render(request, "buy.html", {
        "product": product,
        "quantity": quantity,
        "size": size,
        "delivery_charges": delivery_charges,
        "gst_amt": gst_amt,
        "total": total,
        "amount_in_paise": amount_in_paise,
        "razorpay_order_id": razorpay_order["id"],
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "order": order,
    })
       


def customer(request):
    return render(request,'owner or customer.html')


@csrf_exempt
def payment_success(request):
    if request.method != "POST":
        return redirect("home")

    order_id = request.POST.get("order_id")
    payment_id = request.POST.get("razorpay_payment_id")
    razorpay_order_id = request.POST.get("razorpay_order_id")
    signature = request.POST.get("razorpay_signature")

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user,
    )

    if order.razorpay_order_id != razorpay_order_id:
        messages.error(request, "Payment order verification failed.")
        return redirect("product_detail", id=order.product.products_id)

    client = razorpay.Client(
        auth=(
            settings.RAZORPAY_KEY_ID,
            settings.RAZORPAY_KEY_SECRET,
        )
    )
    try:
        client.utility.verify_payment_signature({
            "razorpay_order_id": razorpay_order_id,
            "razorpay_payment_id": payment_id,
            "razorpay_signature": signature,
        })
    except razorpay.errors.SignatureVerificationError:
        messages.error(request, "Payment verification failed.")
        return redirect("home")
    order.razorpay_payment_id = payment_id
    order.payment_status = "successful"
    order.save(update_fields=["razorpay_payment_id","payment_status",])
    return render(request, "order_success.html", {"order": order})

@login_required
def download_invoice(request, id):
    custom_Customer = request.user
    order = get_object_or_404(Order,id=id,user=custom_Customer)
    customer_profile = get_object_or_404(CustomerProfile,user=custom_Customer)
    if order.payment_status.lower() != "successful":
        return HttpResponse("Invoice is available only after successful payment.",status=403)
    html = render_to_string(
        "invoice.html",
        {
            "order": order,
            "customer": custom_Customer,
            "customer_profile": customer_profile,
        },
        request=request
    )
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (f'attachment; filename="invoice_{order.id}.pdf"')
    pdf_status = pisa.CreatePDF(html,dest=response)
    if pdf_status.err:
        return HttpResponse("Unable to generate invoice.",status=500)
    return response