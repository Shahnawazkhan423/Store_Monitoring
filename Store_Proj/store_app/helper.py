import csv
import os
import tempfile
from datetime import datetime, timedelta
from pytz import timezone as pytz_timezone

from .models import StoreModel, StoreStatusModel, ReportStatus

def generate_data(report_object):
    all_data = []

    # You can filter stores if you want, but here takes first 200
    stores = StoreModel.objects.all()[:200]

    for store in stores:
        row = generate_report_data(store)
        all_data.append(row)

    generate_csv_file(report_object, all_data)
    return report_object


def generate_report_data(store):
    store_timezone = store.timezone_str if store.timezone_str else "America/Chicago"
    local_tz = pytz_timezone(store_timezone)

    utc_now = datetime.now(pytz_timezone("UTC"))
    local_now = utc_now.astimezone(local_tz)

    current_day = local_now.weekday()
    current_time = local_now.time()

    one_hour = get_last_one_hour(store, utc_now)
    one_day = get_last_one_day(store, utc_now)
    one_week = get_last_one_week(store, utc_now)

    data_list = [store.store_id]  # use store_id (your PK field)
    data_list.extend(one_hour.values())
    data_list.extend(one_day.values())
    data_list.extend(one_week.values())

    return data_list


def generate_csv_file(report_object, all_data):
    with tempfile.TemporaryDirectory() as temp_dir:
        file_name = f"{report_object.report_id}.csv"
        file_path = os.path.join(temp_dir, file_name)

        with open(file_path, "w", newline="") as f:
            writer = csv.writer(f)

            writer.writerow([
                "store_id",
                "1 hour uptime", "1 hour downtime", "1 hour unit",
                "1 day uptime", "1 day downtime", "1 day unit",
                "1 week uptime", "1 week downtime", "1 week unit"
            ])

            for row in all_data:
                writer.writerow(row)

        with open(file_path, "rb") as file_obj:
            report_object.report_url.save(file_name, file_obj)

        report_object.status = ReportStatus.COMPLETED
        report_object.save()


def get_last_one_hour(store, utc_now):
    result = {"uptime": 0, "downtime": 0, "unit": "minutes"}

    one_hour_ago = utc_now - timedelta(hours=1)
    logs = store.store_status.filter(timestamp__gte=one_hour_ago).order_by("-timestamp")

    if not logs.exists():
        return result

    last_status = logs.first().status
    if last_status == StoreStatusModel.ACTIVE:
        result["uptime"] = 60
    else:
        result["downtime"] = 60

    return result


def get_last_one_day(store, utc_now):
    result = {"uptime": 0, "downtime": 0, "unit": "minutes"}

    one_day_ago = utc_now - timedelta(days=1)
    logs = store.store_status.filter(timestamp__gte=one_day_ago).order_by("timestamp")

    for log in logs:
        if log.status == StoreStatusModel.ACTIVE:
            result["uptime"] += 1
        else:
            result["downtime"] += 1

    return result


def get_last_one_week(store, utc_now):
    result = {"uptime": 0, "downtime": 0, "unit": "minutes"}

    one_week_ago = utc_now - timedelta(days=7)
    logs = store.store_status.filter(timestamp__gte=one_week_ago).order_by("timestamp")

    for log in logs:
        if log.status == StoreStatusModel.ACTIVE:
            result["uptime"] += 1
        else:
            result["downtime"] += 1

    return result
