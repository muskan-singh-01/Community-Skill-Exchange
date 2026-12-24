
from repositories.booking_repository import BookingRepository

repo = BookingRepository()

# STEP 1: Display all existing bookings
print("ALL BOOKINGS:")

bookings = repo.get_all_bookings()

if bookings:
    for booking in bookings:
        print(booking)
else:
    print("No bookings found.")

# STEP 2: Check existing booking
print("\nCHECKING EXISTING BOOKING:")

booking = repo.get_booking_by_request_id(1)

if booking:
    print("Booking already exists!")
    print("Booking ID:", booking[0])
else:
    print("No booking found for this request.")
