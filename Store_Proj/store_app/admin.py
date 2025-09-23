from django.contrib import admin
from .models import StoreModel,StoreTimingModel,StoreStatusModel,StoreReport

admin.site.register(StoreModel)
class StoreModelAdmin(admin.ModelAdmin):
    list_display = ('store_id', 'timezone_str')
    search_fields = ('timezone_str')

admin.site.register(StoreTimingModel)
class StoreTimingModelAdmin(admin.ModelAdmin):
    list_display = ('store', 'day', 'start_time', 'start_time')
    search_fields = ('store')

admin.site.register(StoreStatusModel)
class StoreStatusModelAdmin(admin.ModelAdmin):
    list_display = ('store','status', 'timestamp')
    search_fields = ('store', 'status')

admin.site.register(StoreReport)
class StoreReportAdmin(admin.ModelAdmin):
    list_display = ('store', 'status', 'report_url')
    search_fields = ('store', 'status')


