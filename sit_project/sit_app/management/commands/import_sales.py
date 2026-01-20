import csv
from datetime import datetime
from django.core.management.base import BaseCommand
from sit_app.models import Country, State, CustomerSegment, Product, Sale

class Command(BaseCommand):
    help = 'Import Bike Sales data from CSV'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Path to Sales.csv')

    def handle(self, *args, **options):
        csv_file = options['csv_file']
        created_count = 0
        max_rows = 10000  #много не беру, долго данные загружать в бд

        with open(csv_file, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            for row in reader:
                if created_count >= max_rows:
                    break

                try:

                    country, _ = Country.objects.get_or_create(name=row['Country'].strip())


                    state, _ = State.objects.get_or_create(
                        name=row['State'].strip(),
                        country=country
                    )


                    segment, _ = CustomerSegment.objects.get_or_create(
                        age_group=row['Age_Group'].strip(),
                        gender=row['Customer_Gender'].strip()
                    )


                    product, _ = Product.objects.get_or_create(
                        name=row['Product'].strip(),
                        category=row['Product_Category'].strip(),
                        subcategory=row['Sub_Category'].strip()
                    )


                    Sale.objects.create(
                        sale_date=datetime.strptime(row['Date'], '%Y-%m-%d').date(),
                        customer_segment=segment,
                        state=state,
                        product=product,
                        order_quantity=int(row['Order_Quantity']),
                        unit_cost=float(row['Unit_Cost']),
                        unit_price=float(row['Unit_Price']),
                        cost=float(row['Cost']),
                        revenue=float(row['Revenue']),
                        profit=float(row['Profit'])
                    )
                    created_count += 1

                except Exception as e:
                    self.stdout.write(self.style.ERROR(f"Error in row: {row['Date']} — {e}"))

        self.stdout.write(self.style.SUCCESS(f'Импорт завершён. Создано записей: {created_count}'))