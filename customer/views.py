
from django.shortcuts import render,redirect,get_object_or_404
from django.views import View
from django.views.generic import TemplateView,ListView,DetailView
from account.models import Products,Cart,Orders
from django.contrib import messages
from django.core.mail import send_mail
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache
from django.urls import reverse_lazy
from django.contrib.auth.views import PasswordResetView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.decorators import login_required
from account.models import Orders, Products  # Import from the accounts app
from .forms import *
from django.urls import reverse
from django.db.models import Avg


# Create your views here.

@login_required
def place_order(request, product_id):
    if request.method == 'POST':
        form = ShippingForm(request.POST)
        if form.is_valid():
            # Get the product based on the product_id
            product = Products.objects.get(id=product_id)
            
            # Create the order
            order = Orders.objects.create(
                product=product,
                user=request.user,
                quantity=1,  # Adjust as needed
                shipping_address=form.cleaned_data['address'],
                delivery_type=form.cleaned_data['delivery_type'],
                phone_number=form.cleaned_data['phone_number'],
                status="OrderPlaced"  # Initial status
            )
            
            # Redirect to order confirmation page
            return redirect('order_confirmation', order_id=order.id)
    else:
        form = ShippingForm()

    return render(request, 'customer/place_order.html', {'form': form})


@login_required
def order_confirmation(request, order_id):
    # Get the order based on the order_id
    order = Orders.objects.get(id=order_id)
    return render(request, 'customer/order_confirmation.html', {'order': order})


def signin_required(fn):
    def inner(request,*args,**kwargs):
        if request.user.is_authenticated:
            return fn(request,*args,**kwargs)
        else:
            messages.error(request,"Please Login First!!!")
            return redirect('log')
    return inner

decorators=[never_cache,signin_required]

@method_decorator(decorator=decorators,name='dispatch')
class CustomerHomeView(TemplateView):
    template_name='home.html'

@method_decorator(decorator=decorators,name='dispatch')
class AboutUsView(TemplateView):
    template_name='aboutus.html'

@method_decorator(decorator=decorators,name='dispatch')
class ReturnView(TemplateView):
    template_name='randr.html'

@method_decorator(decorator=decorators,name='dispatch')
class ContactView(TemplateView):
    template_name='contact.html'

@method_decorator(decorator=decorators,name='dispatch')
class TermView(TemplateView):
    template_name='terms.html'

@method_decorator(decorator=decorators,name='dispatch')
class PrivacyView(TemplateView):
    template_name='privacy.html'

@method_decorator(decorator=decorators,name='dispatch')
class BookNowView(TemplateView):
    template_name='booknow.html'



@method_decorator(decorator=decorators,name='dispatch')
class ProductListView(ListView):
#     @method_decorator(decorator=decorators,name='dispatch')
# class ProductListView(ListView):
    template_name = "productlist.html"
    queryset = Products.objects.all()  # Default queryset
    context_object_name = "products"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cat = self.kwargs.get('cat', None)
        context['cat'] = cat  # Ensure 'cat' is passed to the template
        return context

    def get_queryset(self):
        cat = self.kwargs.get('cat', None)

        # Store the category in session (optional)
        if cat:
            self.request.session['category'] = cat
        else:
            self.request.session['category'] = None

        # Filter the queryset based on the category if provided
        queryset = self.queryset
        if cat:
            queryset = queryset.filter(category=cat)
        
        in_stock = self.request.GET.get('in_stock', None)
        if in_stock == "true":
            queryset = queryset.filter(stock__gt=0)  # Only products with stock > 0

        # Get the sorting filter from the query parameters
        sort_option = self.request.GET.get('sort', None)
        if sort_option == "price_low_to_high":
            queryset = queryset.order_by('price')  # Sort by price ascending
        elif sort_option == "price_high_to_low":
            queryset = queryset.order_by('-price')  # Sort by price descending
        return queryset
    
def searchproduct(request, *args, **kwargs):
    keyword = request.POST.get('searchkey', '').strip()  # Get the search keyword
    cat = request.session.get('category', None)  # Get category from session

    if keyword:
        # Filter by category if it exists; otherwise, filter only by the keyword
        if cat:
            products = Products.objects.filter(title__icontains=keyword, category=cat)
        else:
            products = Products.objects.filter(title__icontains=keyword)

        return render(request, "productlist.html", {"products": products, "cat": cat})
    else:
        # Redirect to 'plist' if category is available; otherwise, to 'home'
        if cat:
            return redirect('plist', cat=cat)
        else:
            return redirect('home')  # Redirect to a safe fallback when no category is set
    
@method_decorator(decorator=decorators, name='dispatch')
# class ProductDetailView(DetailView):
#     model = Products
#     template_name = 'productdetail.html'  # Your template file
#     context_object_name = 'product'  # Name to be used in the template
#     pk_url_kwarg = 'pid'  # URL parameter for the product ID

class ProductDetailView(DetailView):
    model = Products
    template_name = 'productdetail.html'
    context_object_name = 'product'
    pk_url_kwarg = 'pid'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Convert the rating to a float before passing it to the template
        product = context['product']
        context['product_rating'] = float(product.rating) if product.rating is not None else 0
        context['star_range'] = range(1, 6)
        return context

decorators
def addToCart(request,*args,**kwargs):
    try:
        pid=kwargs.get('pid')
        product=Products.objects.get(id=pid)
        user=request.user
        cartcheck=Cart.objects.filter(product=product,user=user).exists()
        if cartcheck:
            cartitem=Cart.objects.get(product=product,user=user)
            cartitem.quantity+=1
            cartitem.save()
            messages.success(request,'CartItem quantity incraesed!!!')
            return redirect('home')
        else:
            cartitem=Cart.objects.create(product=product,user=user)
            messages.success(request,f"{product.title}Added to Cart")
            return redirect('home')
    except Exception as e:
        print(e)
        messages.warning(request,"Something went wrong")
        return redirect('home')

# views.py

# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.views.generic import ListView
# from django.core.mail import send_mail
# from django.contrib.auth.decorators import login_required
# from django.utils.decorators import method_decorator
# from .models import Cart, Orders

@method_decorator(login_required, name='dispatch')
class CartListView(ListView):
    template_name = 'cartlist.html'
    queryset = Cart.objects.all()
    context_object_name = 'carts'

    def get_queryset(self):
        qs = self.queryset.filter(user=self.request.user)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Calculate total price of items in the cart
        total_price = sum(cart.product.price * cart.quantity for cart in context['carts'])
        context['total_price'] = total_price

        return context

def increaseQuantity(request, *args, **kwargs):
    try:
        cid = kwargs.get('id')
        cart = Cart.objects.get(id=cid)
        cart.quantity += 1
        cart.save()
        return redirect('cartlist')
    except Cart.DoesNotExist:
        messages.warning(request, "Cart item not found!")
        return redirect('cartlist')
    except Exception as e:
        messages.warning(request, f"Something went wrong: {e}")
        return redirect('cartlist')

def decreaseQuantity(request, *args, **kwargs):
    try:
        cid = kwargs.get('id')
        cart = Cart.objects.get(id=cid)
        if cart.quantity == 1:
            cart.delete()
            messages.success(request, "Item removed from cart!")
        else:
            cart.quantity -= 1
            cart.save()
        return redirect('cartlist')
    except Cart.DoesNotExist:
        messages.warning(request, "Cart item not found!")
        return redirect('cartlist')
    except Exception as e:
        messages.warning(request, f"Something went wrong: {e}")
        return redirect('cartlist')

def deleteCartItem(request, *args, **kwargs):
    try:
        cid = kwargs.get('id')
        cart = Cart.objects.get(id=cid)
        cart.delete()
        messages.success(request, "Item removed from cart!")
        return redirect('cartlist')
    except Cart.DoesNotExist:
        messages.warning(request, "Cart item not found!")
        return redirect('cartlist')
    except Exception as e:
        messages.warning(request, f"Something went wrong: {e}")
        return redirect('cartlist')

def placeOrderView(request, *args, **kwargs):
    try:
        cid = kwargs.get('id')
        cart = Cart.objects.get(id=cid)

        # Create the order
        order = Orders.objects.create(
            product=cart.product,
            user=request.user,
            quantity=cart.quantity
        )

        # Delete the cart item after order is placed
        cart.delete()

        # Sending email notification
        subject = "Bookstore Order Notification"
        msg = f"Order for {cart.product.title} has been placed!"
        from_email = "sonaminuz@gmail.com"
        to_email = request.user.email
        send_mail(subject, msg, from_email, [to_email], fail_silently=False)

        messages.success(request, f"{cart.product.title} order placed successfully!")
        return redirect('cartlist')
    except Cart.DoesNotExist:
        messages.warning(request, "Cart item not found!")
        return redirect('cartlist')
    except Exception as e:
        messages.warning(request, f"Something went wrong: {e}")
        return redirect('cartlist')

    

@method_decorator(decorator=decorators,name='dispatch')
class OrderListView(ListView):
    template_name='orders.html'
    queryset=Orders.objects.all()
    context_object_name="orders"
    def get_queryset(self):
        qs=self.queryset.filter(user=self.request.user)
        return qs

decorators
def cancelOrder(request,*args,**kwargs):
    try:
        oid=kwargs.get('id')
        order=Orders.objects.get(id=oid)
        order.status="Cancelled"
        order.save()
        messages.success(request,"Order Cancelled!!")
        return redirect('orders')
    except:
        messages.warning(request,"Something Went Wrong!!")
        return redirect('orders')


@signin_required
def view_reviews(request, pk):
    product = get_object_or_404(Products, pk=pk)
    reviews = ProductReview.objects.filter(product=product)
    # reply_form = ReviewReplyForm()

    if request.method == 'POST':
        # Handle review deletion
        if 'delete_review' in request.POST:
            review_id = request.POST.get('delete_review')
            review = get_object_or_404(ProductReview, id=review_id)
            if request.user.is_superuser:
                review.delete()
                return redirect('view_reviews', pk=pk)

        # Handle replying to a review
        # if 'reply_to_review' in request.POST:
        #     review_id = request.POST.get('reply_to_review')
        #     review = get_object_or_404(ProductReview, id=review_id)
            
        #     # Check if a reply already exists for this review
        #     existing_reply = ReviewReply.objects.filter(review=review).first()
        #     if existing_reply:
        #         messages.error(request, "A reply already exists for this review.")
        #         return redirect('view_reviews', pk=pk)

            # reply_form = ReviewReplyForm(request.POST)
            # if reply_form.is_valid() and request.user.is_superuser:
            #     reply = reply_form.save(commit=False)
            #     reply.review = review
            #     reply.admin = request.user
            #     reply.save()
            #     return redirect('view_reviews', pk=pk)

    return render(request, 'view_review.html', {
        'product': product,
        'reviews': reviews,
        # 'reply_form': reply_form,
    })


@signin_required
def add_review(request, id):
    product = get_object_or_404(Products, id=id)
    has_delivered_order = Orders.objects.filter(
        user=request.user,
        product=product,
        status='Delivered'
    ).exists()
    
    if not has_delivered_order:
        messages.error(request, "You can only review products you have bought and received.")
        return redirect('pdetail', pid=product.id)  # Corrected here
    
    if request.method == 'POST':
        form = ProductReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.product = product
            review.save()
            messages.success(request, "Your review has been added successfully!")
            return redirect('pdetail', pid=product.id)
    else:
        form = ProductReviewForm()
    
    return render(request, 'add_review.html', {'form': form, 'product': product})


@signin_required
def update_review(request, review_id):
    review = get_object_or_404(ProductReview, id=review_id)

    # Ensure the product's category exists before rendering the template
    if not review.product.category:
        # Redirect to a fallback page if the category is missing
        return redirect('shop')

    if request.method == 'POST':
        form = ProductReviewForm(request.POST, instance=review)
        
        if form.is_valid():
            form.save()
            return redirect(reverse('pdetail', kwargs={'id': review.product.id}))
    else:
        form = ProductReviewForm(instance=review)

    return render(request, 'add_review.html', {'form': form, 'review': review})


@signin_required
def delete_review(request, id):
    review = get_object_or_404(ProductReview, id=id, user=request.user)
    product_id = review.product.id
    if request.method == 'POST':
        review.delete()
        return redirect('pdetail', id=product_id)
    return render(request, 'add_review.html', {'review':review})
    

    
