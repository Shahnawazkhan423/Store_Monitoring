from django.db import models

# Create your models here.
class StoreModel(models.Model):
    store_id = models.CharField(max_length=50,primary_key=True)
    timezone_str = models.CharField(max_length=50,blank=True,null=True)
    def __str__(self):
        return self.store_id

class DayChoiceModel(models.IntegerChoices):
    MONDAY = 0
    TUESDAY = 1
    WEDNESDAY = 2
    THURSDAY = 3
    FRIDAY = 4
    SATURADAY = 5
    SUNDAY = 6

class StoreTimingModel(models.Model):
    store = models.ForeignKey(StoreModel,on_delete=models.CASCADE)
    day = models.IntegerField(choices=DayChoiceModel.choices)
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.store.store_id} - {self.day}"
    
class StatusModel(models.IntegerChoices):
    ACTIVE = 1
    INACTIVE = 0

class StoreStatusModel(models.Model):
    store = models.ForeignKey(StoreModel,on_delete=models.CASCADE,related_name="store_status")
    status = models.IntegerField(choices=StatusModel.choices)
    timestamp = models.DateTimeField(blank=True,null=True)

    def __self__(self):
        return f'{self.store.store_id}- {self.status}'
    
class ReportStatus(models.IntegerChoices):
    PENDING = 0
    COMPLETED = 1 

class StoreReport(models.Model):
    report_id = models.BigIntegerField(primary_key=True, unique=True)
    store = models.ForeignKey(StoreModel,on_delete=models.CASCADE)
    status = models.IntegerField(choices=ReportStatus.choices)
    report_url = models.FileField(upload_to="reports/",null=True,blank=True)

    def __str__(self):
        return f'{self.store.store_id} - {self.status}'
    

