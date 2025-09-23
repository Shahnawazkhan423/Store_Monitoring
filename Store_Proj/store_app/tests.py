from django.test import TestCase
from .models import StoreModel,StoreTimingModel,StoreStatusModel

class AllTestCase(TestCase):
    def setUp(self):
        self.store_id = "f6e4d870-a273-49cf-be4d-1bf529e26ff3"
        StoreModel.objects.create(store_id=self.store_id, timezone_str="America/Boise")

    def test_generate_report_id(self):
        response = self.client.post(f"/trigger_report/{self.store_id}/")
        self.assertEqual(response.status_code, 200)

    def test_report_generate(self):
        response = self.client.get("/get_report/id/")
        self.assertEqual(response.status_code, 200)

    def test_create_store_timing(self):
        StoreTimingModel.objects.create(store=self.store_id,day="1",start_time="00:00:00",end_time="00:01:00")
        timing = StoreTimingModel.objects.get(store=self.store_id)
        self.assertEqual(timing.day, "1")

    def test_create_store_status(self):
        StoreStatusModel.objects.create(
            store=self.store_id,
            status="active",
            timestamp="2024-10-03 23:33:20.412748"
        )
        status = StoreStatusModel.objects.get(store=self.store_id)
        self.assertEqual(status.status, "active")

    def trigger_report_invalid(self):
        response = self.client.post("/trigger_report/invalid_store/")
        self.assertEqual(response.status_code, 404)

    def get_report_invalid_id(self):
        response = self.client.get("/get_report/invalid_id/")
        self.assertEqual(response.status_code, 404)

    def create_duplicate_store(self):
        with self.assertRaises(Exception):
            StoreModel.objects.create(store_id=self.store_id, timezone_str="America/New_York")

    def store_timing_invalid_day(self):
        with self.assertRaises(Exception):
            StoreTimingModel.objects.create(store=self.store_id, day="invalid", start_time="00:00:00", end_time="00:01:00")

    def store_status_invalid_timestamp(self):
        with self.assertRaises(Exception):
            StoreStatusModel.objects.create(store=self.store_id, status="active", timestamp="bad_timestamp")

    def report_response_contains_report_id(self):
        response = self.client.post(f"/trigger_report/{self.store_id}/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("report_id", response.json())

 




