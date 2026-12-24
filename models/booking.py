
from datetime import datetime


class Booking:

    def __init__(
        self,
        booking_id,
        request_id,
        offer_id,
        session_date,
        start_time,
        end_time,
        status="scheduled"
    ):
        self.booking_id = booking_id
        self.request_id = request_id
        self.offer_id = offer_id
        self.session_date = session_date
        self.start_time = start_time
        self.end_time = end_time
        self.status = status

    def display_booking(self):
        print("Booking ID:", self.booking_id)
        print("Request ID:", self.request_id)
        print("Offer ID:", self.offer_id)
        print("Session Date:", self.session_date)
        print("Start Time:", self.start_time)
        print("End Time:", self.end_time)
        print("Status:", self.status)

    def validate_time(self):
        start = datetime.strptime(self.start_time, "%H:%M")
        end = datetime.strptime(self.end_time, "%H:%M")

        if end > start:
            return True

        return False

    def complete_booking(self):
        if self.status == "scheduled":
            self.status = "completed"
            print("Session completed successfully!")
        else:
            print("Only scheduled bookings can be completed.")

    def cancel_booking(self):
        if self.status == "scheduled":
            self.status = "cancelled"
            print("Booking cancelled successfully.")
        else:
            print("This booking cannot be cancelled.")
