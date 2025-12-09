from django.contrib import admin
from .models import Forecast

@admin.register(Forecast)
class ForecastAdmin(admin.ModelAdmin):
    list_display = ('calculation_date', 'recipient', 'sales', 'operating_profit', 'created_at')
    list_filter = ('recipient', 'calculation_date')
    search_fields = ('recipient', 'memo')
    date_hierarchy = 'calculation_date'
