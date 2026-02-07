from django.shortcuts import render
from django.utils import timezone
from datetime import timedelta
from .models import Sale, Product
import json
from django.db.models import Sum
from django.db.models.functions import TruncDate, TruncMonth


def reports(request):
    today = timezone.now().date()

    # Daily total (today)
    daily_sales = Sale.objects.filter(created_at__date=today)
    daily_total = sum(s.total_amount for s in daily_sales)

    # Monthly total (this month)
    now = timezone.now()
    monthly_sales = Sale.objects.filter(
        created_at__year=now.year,
        created_at__month=now.month
    )
    monthly_total = sum(s.total_amount for s in monthly_sales)

    # Low stock
    low_stock_products = Product.objects.filter(quantity__lt=5)

    # Sales history
    all_sales = Sale.objects.all().order_by('-created_at')

    # -------- CHART DATA --------

    last_7_days = timezone.now() - timedelta(days=6)

    daily_chart = (
        Sale.objects
        .filter(created_at__date__gte=last_7_days)
        .annotate(day=TruncDate('created_at'))
        .values('day')
        .annotate(total=Sum('total_amount'))
        .order_by('day')
    )

    daily_labels = [d['day'].strftime('%d %b') for d in daily_chart]
    daily_totals = [float(d['total']) for d in daily_chart]

    monthly_chart = (
        Sale.objects
        .annotate(month=TruncMonth('created_at'))
        .values('month')
        .annotate(total=Sum('total_amount'))
        .order_by('month')[:6]
    )

    monthly_labels = [m['month'].strftime('%b %Y') for m in monthly_chart]
    monthly_totals = [float(m['total']) for m in monthly_chart]

    context = {
        'daily_total': daily_total,
        'monthly_total': monthly_total,
        'low_stock_products': low_stock_products,
        'all_sales': all_sales,
        'daily_labels': json.dumps(daily_labels),
        'daily_totals': json.dumps(daily_totals),
        'monthly_labels': json.dumps(monthly_labels),
        'monthly_totals': json.dumps(monthly_totals),
    }

    return render(request, 'inventory/reports.html', context)
