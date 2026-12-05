from django.test import TestCase
from django.urls import reverse

from bookings.models import Booking
from payments.models import Payment
from routes.models import BusRoute
from schedules.models import Schedule


class BusSystemPageTests(TestCase):
    def setUp(self):
        self.route = BusRoute.objects.create(
            route_name="Test route",
            start_point="North Station",
            end_point="Central Station",
            distance_km=12,
        )
        self.schedule = Schedule.objects.create(
            route=self.route,
            departure_time="09:15",
            arrival_time="10:00",
            fare=45,
        )
        Booking.objects.create(
            passenger_name="Test Passenger",
            schedule=self.schedule,
            seats_booked=2,
        )
        Payment.objects.create(passenger_name="Test Passenger", amount=90)

    def test_home_displays_record_counts_and_navigation(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Automated Bus Scheduling System")
        self.assertContains(response, "href=\"/routes/\"")
        self.assertEqual(response.context["route_count"], 1)
        self.assertEqual(response.context["schedule_count"], 1)
        self.assertEqual(response.context["booking_count"], 1)
        self.assertEqual(response.context["payment_count"], 1)

    def test_routes_and_schedules_use_model_fields(self):
        routes_response = self.client.get("/routes/")
        schedules_response = self.client.get("/schedules/")

        self.assertContains(routes_response, "Test route")
        self.assertContains(routes_response, "12.0 km")
        self.assertContains(schedules_response, "09:15")
        self.assertContains(schedules_response, "10:00")
        self.assertContains(schedules_response, "₹45.00")

    def test_bookings_and_payments_show_existing_record_fields(self):
        bookings_response = self.client.get("/bookings/")
        payments_response = self.client.get("/payments/")

        self.assertContains(bookings_response, "Test Passenger")
        self.assertContains(bookings_response, "Central Station")
        self.assertContains(bookings_response, ">2<")
        self.assertContains(payments_response, "Test Passenger")
        self.assertContains(payments_response, "₹90.00")
        self.assertContains(payments_response, "Existing record (status not tracked)")

    def test_guest_can_book_seats_and_receive_demo_payment(self):
        response = self.client.post(
            reverse("booking_create"),
            {
                "passenger_name": "New Passenger",
                "schedule": self.schedule.pk,
                "seats_booked": 2,
            },
        )

        self.assertRedirects(
            response,
            reverse("booking_success", args=[Booking.objects.latest("pk").pk]),
        )
        booking = Booking.objects.latest("pk")
        payment = Payment.objects.get(booking=booking)
        self.assertEqual(payment.passenger_name, "New Passenger")
        self.assertEqual(payment.amount, 90)
        self.assertEqual(payment.status, Payment.Status.DEMO)

    def test_booking_form_shows_fare_and_available_seats(self):
        response = self.client.get(reverse("booking_create"))

        self.assertContains(response, "₹45.00 per seat")
        self.assertContains(response, "38 seats left")

    def test_booking_cannot_exceed_schedule_seat_capacity(self):
        limited_schedule = Schedule.objects.create(
            route=self.route,
            departure_time="12:00",
            arrival_time="12:45",
            fare=45,
            seat_capacity=3,
        )
        Booking.objects.create(
            passenger_name="Already booked",
            schedule=limited_schedule,
            seats_booked=2,
        )

        response = self.client.post(
            reverse("booking_create"),
            {
                "passenger_name": "Too many seats",
                "schedule": limited_schedule.pk,
                "seats_booked": 2,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Only 1 seat(s) remain")
        self.assertFalse(Booking.objects.filter(passenger_name="Too many seats").exists())

    def test_booking_requires_at_least_one_seat(self):
        response = self.client.post(
            reverse("booking_create"),
            {
                "passenger_name": "No seats",
                "schedule": self.schedule.pk,
                "seats_booked": 0,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ensure this value is greater than or equal to 1")
        self.assertFalse(Booking.objects.filter(passenger_name="No seats").exists())
