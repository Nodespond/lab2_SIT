from django.shortcuts import render
from django.db.models import Sum
from .models import Country, State, CustomerSegment, Product, Sale
from django.core.paginator import Paginator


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

