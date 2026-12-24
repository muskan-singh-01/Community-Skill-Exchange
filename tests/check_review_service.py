
from services.review_service import ReviewService

review_service = ReviewService()

# STEP 1: Reviews received by Muskan
print("REVIEWS RECEIVED BY MUSKAN:")

reviews = review_service.get_reviews_received_by_user(1)

if reviews:
    for review in reviews:
        print(review)
else:
    print("No reviews received.")

# STEP 2: Reviews given by Rahul
print("\nREVIEWS GIVEN BY RAHUL:")

reviews = review_service.get_reviews_given_by_user(2)

if reviews:
    for review in reviews:
        print(review)
else:
    print("No reviews given.")

# STEP 3: Average rating of Muskan
print("\nMUSKAN'S AVERAGE RATING:")

average_rating, total_reviews = (
    review_service.get_average_rating(1)
)

print("Average Rating:", average_rating)
print("Total Reviews:", total_reviews)
