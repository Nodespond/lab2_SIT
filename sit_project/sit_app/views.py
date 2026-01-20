from django.shortcuts import render
from django.db.models import Sum
from .models import Country, State, CustomerSegment, Product, Sale


def index(request):
    context = {
        'countries': Country.objects.all()[:15],
        'states': State.objects.select_related('country').all()[:20],
        'customer_segments': CustomerSegment.objects.all(),
        'products': Product.objects.all()[:15],


        'all_sales': Sale.objects.select_related('product', 'state', 'customer_segment').order_by('-sale_date'),

        'revenue_by_country': Sale.objects
                              .values('state__country__name')
                              .annotate(total_revenue=Sum('revenue'))
                              .order_by('-total_revenue')[:10],

        'top_products': Sale.objects
                        .values('product__name')
                        .annotate(total_profit=Sum('profit'))
                        .order_by('-total_profit')[:8],
    }
    return render(request, 'index.jinja2', context)