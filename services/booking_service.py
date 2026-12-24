
from datetime import datetime, date

from repositories.booking_repository import BookingRepository
from repositories.skill_request_repository import SkillRequestRepository


class BookingService:

    def __init__(self):
        self.booking_repo = BookingRepository()
        self.request_repo = SkillRequestRepository()

    def get_offers_for_request(self, request_id, learner_id):
        if not isinstance(request_id, int) or request_id <= 0:
            raise ValueError("Invalid request ID")
        if not isinstance(learner_id, int) or learner_id <= 0:
            raise ValueError("Invalid learner ID")

        request = self.booking_repo.get_request_details(request_id)

        if not request:
            raise ValueError("Request not found")

        requester_id, skill_id, status = request

        if requester_id != learner_id:
            raise ValueError("You can only book your own learning request")

        if status != "accepted":
            raise ValueError("Only accepted requests can be booked")

        return self.booking_repo.get_active_offers_for_skill(
            skill_id, learner_id
        )

    def create_booking(self, data):
        request_id = data.get("request_id")
        offer_id = data.get("offer_id")
        learner_id = data.get("learner_id")
        session_date = data.get("session_date")
        start_time = data.get("start_time")
        end_time = data.get("end_time")

        if not isinstance(request_id, int) or request_id <= 0:
            raise ValueError("Invalid request ID")

        if not isinstance(offer_id, int) or offer_id <= 0:
            raise ValueError("Invalid offer ID")

        if not isinstance(learner_id, int) or learner_id <= 0:
            raise ValueError("Invalid learner ID")

        request = self.booking_repo.get_request_details(request_id)

        if not request:
            raise ValueError("Request not found")

        requester_id, request_skill_id, request_status = request

        if requester_id != learner_id:
            raise ValueError("You can only book your own learning request")

        if request_status != "accepted":
            raise ValueError("Request must be accepted before booking")

        offer = self.booking_repo.get_offer_details(offer_id)

        if not offer:
            raise ValueError("Offer not found")

        provider_id, offer_skill_id, offer_status = offer

        if offer_status != "active":
            raise ValueError("Selected teacher offer is not active")

        if request_skill_id != offer_skill_id:
            raise ValueError("Request and teacher offer skills do not match")

        if provider_id == learner_id:
            raise ValueError("You cannot book yourself as a teacher")

        existing_booking = self.booking_repo.get_booking_by_request_id(
            request_id
        )

        if existing_booking:
            raise ValueError("This learning request already has a booking")

        try:
            booking_date = datetime.strptime(
                session_date, "%Y-%m-%d"
            ).date()
        except (ValueError, TypeError):
            raise ValueError("Date must be in YYYY-MM-DD format")

        if booking_date < date.today():
            raise ValueError("Booking date cannot be in the past")

        try:
            start = datetime.strptime(start_time, "%H:%M").time()
            end = datetime.strptime(end_time, "%H:%M").time()
        except (ValueError, TypeError):
            raise ValueError("Time must be in HH:MM format")

        if end <= start:
            raise ValueError("End time must be after start time")

        return self.booking_repo.create_booking(
            request_id,
            offer_id,
            session_date,
            start_time,
            end_time
        )

    def get_all_bookings(self):
        return self.booking_repo.get_all_bookings()

    def get_bookings_for_user(self, user_id):
        if not isinstance(user_id, int) or user_id <= 0:
            raise ValueError("Invalid user ID")

        return self.booking_repo.get_bookings_for_user(user_id)

    def update_booking_status(self, booking_id, user_id, new_status):

        if not isinstance(booking_id, int) or booking_id <= 0:
            raise ValueError("Invalid booking ID")

        if not isinstance(user_id, int) or user_id <= 0:
            raise ValueError("Invalid user ID")

        if new_status not in ("completed", "cancelled"):
            raise ValueError("Invalid booking status")

        booking = self.booking_repo.get_booking_details_for_status_update(
            booking_id
        )

        if not booking:
            raise ValueError("Booking not found")

        learner_id, provider_id, current_status = booking

        if user_id not in (learner_id, provider_id):
            raise ValueError("You are not authorized to update this booking")

        if current_status != "scheduled":
            raise ValueError(
                "Only scheduled bookings can be updated"
            )

        return self.booking_repo.update_booking_status(
            booking_id, new_status
        )
