from django.shortcuts import render, redirect

def home(request):
    """Render the home page."""
    return render(request, 'scart_app/home.html')

def add_to_cart(request):
    """Add an item to the cart."""
    if request.method == 'POST':
        item_name = request.POST.get('item_name')
        item_cost = float(request.POST.get('item_cost', 0))
        cart = request.session.get('cart', [])
        cart.append({'name': item_name, 'cost': item_cost})
        request.session['cart'] = cart
    return redirect('view_cart')

def view_cart(request):
    """View the cart and calculate total cost."""
    cart = request.session.get('cart', [])
    total_cost = sum(item['cost'] for item in cart)
    return render(request, 'scart_app/cart.html', {'cart': cart, 'total_cost': total_cost})

def clear_cart(request):
    """Clear the cart."""
    request.session['cart'] = []
    return redirect('view_cart')
