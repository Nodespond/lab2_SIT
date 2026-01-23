from django.shortcuts import render, redirect
from django.db.models import Sum
from django.urls import reverse

from .models import Country, State, CustomerSegment, Product, Sale
from django.core.paginator import Paginator
from .forms import SaleForm


def index(request):
    countries = Country.objects.all()[:15]
    states = State.objects.select_related('country').all()[:20]
    customer_segments = CustomerSegment.objects.all()
    products = Product.objects.all()[:15]

    all_sales_qs = Sale.objects.select_related(
        'product', 'state', 'customer_segment'
    ).order_by('-sale_date')

    PAGE_RECORDS = 25

    paginator = Paginator(all_sales_qs, PAGE_RECORDS)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    revenue_by_country = Sale.objects \
                             .values('state__country__name') \
                             .annotate(total_revenue=Sum('revenue')) \
                             .order_by('-total_revenue')[:10]

    top_products = Sale.objects \
                       .values('product__name') \
                       .annotate(total_profit=Sum('profit')) \
                       .order_by('-total_profit')[:8]

    context = {
        'countries': countries,
        'states': states,
        'customer_segments': customer_segments,
        'products': products,

        'page_obj': page_obj,

        'revenue_by_country': revenue_by_country,
        'top_products': top_products,
    }

    return render(request, 'index.jinja2', context)

def product_sales_view(request):
    from django.urls import reverse  # если ещё не импортировано

    if request.method == 'POST':
        action = request.POST.get('action')
        sale_id = request.POST.get('sale_id')

        if sale_id:
            try:
                sale = Sale.objects.get(id=sale_id)
            except Sale.DoesNotExist:
                sale = None

            if action == 'delete' and sale:
                sale.delete()
                return redirect('product_sales')

            elif action == 'save' and sale:
                form = SaleForm(request.POST, instance=sale)
                if form.is_valid():
                    instance = form.save(commit=False)
                    instance.cost = instance.unit_cost * instance.order_quantity
                    instance.revenue = instance.unit_price * instance.order_quantity
                    instance.profit = instance.revenue - instance.cost
                    instance.save()
                    return redirect('product_sales')
            # если форма невалидна или sale не найден — просто продолжаем

        # Добавление новой записи (как было раньше)
        else:
            form = SaleForm(request.POST)
            if form.is_valid():
                instance = form.save(commit=False)
                instance.cost = instance.unit_cost * instance.order_quantity
                instance.revenue = instance.unit_price * instance.order_quantity
                instance.profit = instance.revenue - instance.cost
                instance.save()
                return redirect('product_sales')

    else:
        form = SaleForm()

    # Пагинация
    sales_qs = Sale.objects.select_related('product', 'state', 'customer_segment').order_by('-sale_date')
    ITEMS_PER_PAGE = 25
    paginator = Paginator(sales_qs, ITEMS_PER_PAGE)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    context = {
        'form': form,
        'page_obj': page_obj,  # вместо sales
        'index_url': reverse('index'),
        'products': Product.objects.all().order_by('name'),
        'states': State.objects.all().order_by('name'),
        'customer_segments': CustomerSegment.objects.all(),
    }
    return render(request, 'prod_sales.jinja2', context)

