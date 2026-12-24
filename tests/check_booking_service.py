from services.booking_service import BookingService

booking_service = BookingService()

print("ALL BOOKINGS:")

for booking in booking_service.get_all_bookings():
    print(booking)

print("\nCHECKING EXISTING BOOKING:")

booking = booking_service.booking_repo.get_booking_by_request_id(2)

if booking:
    print("Booking already exists!")
    print("Booking ID:", booking[0])
else:
    print("No booking found.")