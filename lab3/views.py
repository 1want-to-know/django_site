from decimal import Decimal

from django.contrib import messages
from django.db.models import Avg
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import Laptop, NewsletterSubscriber, Rating


def _get_cart(request):
    return request.session.get('cart', {})


def _save_cart(request, cart):
    request.session['cart'] = cart
    request.session.modified = True


def _get_cart_items(request):
    cart = _get_cart(request)
    items = []
    total = Decimal('0')
    for laptop_id, quantity in cart.items():
        laptop = Laptop.objects.filter(id=int(laptop_id)).first()
        if laptop:
            line_total = laptop.price * quantity
            items.append({
                'laptop': laptop,
                'quantity': quantity,
                'line_total': line_total,
            })
            total += line_total
    return items, total


def _laptop_url(laptop_id):
    return f'/laptop/?id={laptop_id}'


def _ensure_session_key(request):
    if not request.session.session_key:
        request.session.create()
    return request.session.session_key


def home(request):
    items = Laptop.objects.all()
    return render(request, 'lab3/home.html', {'items': items})


def laptops(request):
    category = request.GET.get('category')
    laptops_qs = Laptop.objects.all()

    if category:
        laptops_qs = Laptop.objects.filter(category__categ=category)

    return render(request, 'lab3/laptops.html', {'items': laptops_qs})


def laptop(request):
    laptop_id = request.GET.get('id')
    item = Laptop.objects.filter(id=laptop_id).first()

    avg_rating = None
    rating_count = 0
    user_rating = None

    if item:
        stats = item.ratings.aggregate(avg=Avg('score'))
        avg_rating = stats['avg']
        rating_count = item.ratings.count()
        session_key = _ensure_session_key(request)
        existing = item.ratings.filter(session_key=session_key).first()
        if existing:
            user_rating = existing.score

    return render(request, 'lab3/laptop.html', {
        'item': item,
        'avg_rating': avg_rating,
        'rating_count': rating_count,
        'user_rating': user_rating,
    })


def cart(request):
    items, total = _get_cart_items(request)
    return render(request, 'lab3/cart.html', {
        'cart_items': items,
        'total': total,
    })


@require_POST
def add_to_cart(request):
    laptop_id = request.POST.get('laptop_id')
    laptop = Laptop.objects.filter(id=laptop_id).first()

    if not laptop:
        messages.error(request, 'Product not found.')
        return redirect('laptops')

    cart = _get_cart(request)
    key = str(laptop_id)
    cart[key] = cart.get(key, 0) + 1
    _save_cart(request, cart)
    messages.success(request, f'"{laptop.name}" added to cart.')
    return redirect(_laptop_url(laptop_id))


@require_POST
def update_cart(request):
    laptop_id = request.POST.get('laptop_id')
    action = request.POST.get('action')
    cart = _get_cart(request)
    key = str(laptop_id)

    if key not in cart:
        return redirect('cart')

    if action == 'increase':
        cart[key] += 1
    elif action == 'decrease':
        cart[key] -= 1
        if cart[key] <= 0:
            del cart[key]
    elif action == 'remove':
        del cart[key]

    _save_cart(request, cart)
    return redirect('cart')


@require_POST
def buy_cart(request):
    items, total = _get_cart_items(request)

    if not items:
        messages.error(request, 'Your cart is empty.')
        return redirect('cart')

    _save_cart(request, {})
    messages.success(request, f'Order placed successfully! Total: {total} UAH')
    return redirect('cart')


@require_POST
def rate_laptop(request):
    laptop_id = request.POST.get('laptop_id')
    score = request.POST.get('score')
    item = Laptop.objects.filter(id=laptop_id).first()

    if not item:
        messages.error(request, 'Product not found.')
        return redirect('laptops')

    try:
        score = int(score)
    except (TypeError, ValueError):
        messages.error(request, 'Invalid rating.')
        return redirect(_laptop_url(laptop_id))

    if score < 1 or score > 5:
        messages.error(request, 'Rating must be between 1 and 5.')
        return redirect(_laptop_url(laptop_id))

    session_key = _ensure_session_key(request)
    Rating.objects.update_or_create(
        laptop=item,
        session_key=session_key,
        defaults={'score': score},
    )
    messages.success(request, 'Thank you for your rating!')
    return redirect(_laptop_url(laptop_id))


@require_POST
def subscribe_newsletter(request):
    email = request.POST.get('email', '').strip()

    if not email:
        messages.error(request, 'Please enter your email to subscribe.')
        return redirect(request.META.get('HTTP_REFERER', 'home'))

    if NewsletterSubscriber.objects.filter(email=email).exists():
        messages.info(request, 'This email is already subscribed.')
    else:
        NewsletterSubscriber.objects.create(email=email)
        messages.success(request, 'You have successfully subscribed to the newsletter!')

    return redirect(request.META.get('HTTP_REFERER', 'home'))
