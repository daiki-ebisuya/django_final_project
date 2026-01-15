from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import *
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Product, Basket, BasketItem
from django.contrib.auth.decorators import user_passes_test

def index(request):
    return render(request,'index.html')

def product_list(request):
    return render(request, "product_list.html")

def basket_view(request):
    return render(request, "basket.html")

def RegisterView(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'],
            )
            user.is_staff = False
            user.save()
            messages.success(request, "Registration successful. Please log in.")
            return redirect('store_content:login')
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form}) #request object, template name, context dictionary後で調べる

def LoginView(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,#authenticate function checks the username and password
                username=form.cleaned_data['uname'],
                password=form.cleaned_data['password']
            )
            if user is not None:#if authentication is successful
                login(request, user)
                messages.success(request, "Login successful.")
                return redirect('store_content:index')
            else:
                messages.error(request, "Invalid username or password.")
    else:
        form = LoginForm() 
    return render(request, 'login.html', {'form': form})

def LogoutView(request):
    logout(request)
    return redirect("/")

def product_list(request):
    products = Product.objects.all()
    return render(request, "product_list.html",{"products": products})


@login_required
def product_add(request):
    if not request.user.is_staff:
        return redirect('store_content:index')
    else:
        if request.method == "POST":
            name = request.POST.get("name")
            price = request.POST.get("price")
            Product.objects.create(name=name, price=price)
            return redirect('store_content:product_list')
    return render(request, "product_add.html")

@login_required
def add_to_basket(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    basket, created = Basket.objects.get_or_create(user=request.user, status='PENDING')
    item, created = BasketItem.objects.get_or_create(basket=basket, product=product)

    if not created:
        item.quantity += 1
        item.save()

    return redirect('store_content:product_list')

@login_required
def basket_view(request):
    basket = Basket.objects.filter(
        user=request.user,
        status='PENDING'
    ).first()

    return render(request, "basket.html", {"basket": basket})

@login_required
def history_view(request):
    baskets = Basket.objects.filter(
        user = request.user,
        status = 'APPROVED'
    ).order_by('-created_at')
    return render(request, "history.html", {"baskets": baskets})




def staff_required(user):
    return user.is_staff


@user_passes_test(staff_required)
def staff_customer_list(request):
    customers = User.objects.filter(is_staff=False)

    return render(
        request,
        "customer_list.html",
        {"customers": customers}
    )




@user_passes_test(staff_required)
def staff_customer_detail(request, user_id):
    customer = get_object_or_404(User, id=user_id)

    baskets = Basket.objects.filter(user=customer, status = 'APPROVED').prefetch_related(
        "items__product"
    )

    return render(
        request,
        "customer_detail.html",
        {
            "customer": customer,
            "baskets": baskets,
        }
    )

@user_passes_test(staff_required)
def staff_customer_items(request, user_id):
    customer = get_object_or_404(User, id=user_id)

    baskets = (
        Basket.objects
        .filter(user=customer, status="APPROVED")
        .prefetch_related("items__product")
        .order_by("-created_at")
    )

    return render(
        request,
        "customer_items.html",
        {
            "customer": customer,
            "baskets": baskets,
        }
    )

@user_passes_test(staff_required)
def product_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")
        product.name = name
        product.price = price
        product.save()
        return redirect('store_content:product_list')
    else:
        return render(request, "product_update.html", {"product": product})

