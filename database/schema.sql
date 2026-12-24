
CREATE DATABASE IF NOT EXISTS community_skill_exchange;

USE community_skill_exchange;

-- 1. USERS TABLE
CREATE TABLE IF NOT EXISTS users (
    user_id INT NOT NULL AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    phone VARCHAR(10) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'resident',
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id),
    UNIQUE KEY email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;


-- 2. SKILLS TABLE
CREATE TABLE IF NOT EXISTS skills (
    skill_id INT NOT NULL AUTO_INCREMENT,
    skill_name VARCHAR(100) NOT NULL,
    category VARCHAR(100) NOT NULL,
    description TEXT,
    PRIMARY KEY (skill_id),
    UNIQUE KEY skill_name (skill_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;


-- 3. SKILL OFFERS TABLE
CREATE TABLE IF NOT EXISTS skill_offers (
    offer_id INT NOT NULL AUTO_INCREMENT,
    provider_id INT NOT NULL,
    skill_id INT NOT NULL,
    description TEXT,
    experience_years INT DEFAULT '0',
    availability VARCHAR(100) DEFAULT NULL,
    status VARCHAR(20) DEFAULT 'active',
    PRIMARY KEY (offer_id),
    KEY fk_offer_provider (provider_id),
    KEY fk_offer_skill (skill_id),
    CONSTRAINT fk_offer_provider
        FOREIGN KEY (provider_id) REFERENCES users (user_id),
    CONSTRAINT fk_offer_skill
        FOREIGN KEY (skill_id) REFERENCES skills (skill_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;


-- 4. SKILL REQUESTS TABLE
CREATE TABLE IF NOT EXISTS skill_requests (
    request_id INT NOT NULL AUTO_INCREMENT,
    requester_id INT NOT NULL,
    skill_id INT NOT NULL,
    description TEXT,
    preferred_time VARCHAR(100) DEFAULT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    PRIMARY KEY (request_id),
    KEY fk_request_user (requester_id),
    KEY fk_request_skill (skill_id),
    CONSTRAINT fk_request_skill
        FOREIGN KEY (skill_id) REFERENCES skills (skill_id),
    CONSTRAINT fk_request_user
        FOREIGN KEY (requester_id) REFERENCES users (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;


-- 5. BOOKINGS TABLE
CREATE TABLE IF NOT EXISTS bookings (
    booking_id INT NOT NULL AUTO_INCREMENT,
    request_id INT NOT NULL,
    offer_id INT NOT NULL,
    session_date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    status VARCHAR(20) DEFAULT 'scheduled',
    PRIMARY KEY (booking_id),
    KEY fk_booking_request (request_id),
    KEY fk_booking_offer (offer_id),
    CONSTRAINT fk_booking_offer
        FOREIGN KEY (offer_id) REFERENCES skill_offers (offer_id),
    CONSTRAINT fk_booking_request
        FOREIGN KEY (request_id) REFERENCES skill_requests (request_id),
    CONSTRAINT chk_booking_time
        CHECK (end_time > start_time)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;


-- 6. REVIEWS TABLE
CREATE TABLE IF NOT EXISTS reviews (
    review_id INT NOT NULL AUTO_INCREMENT,
    booking_id INT NOT NULL,
    reviewer_id INT NOT NULL,
    reviewee_id INT NOT NULL,
    rating INT NOT NULL,
    comment TEXT,
    PRIMARY KEY (review_id),
    UNIQUE KEY uq_booking_reviewer (booking_id, reviewer_id),
    KEY fk_review_reviewer (reviewer_id),
    KEY fk_review_reviewee (reviewee_id),
    CONSTRAINT fk_review_booking
        FOREIGN KEY (booking_id) REFERENCES bookings (booking_id),
    CONSTRAINT fk_review_reviewee
        FOREIGN KEY (reviewee_id) REFERENCES users (user_id),
    CONSTRAINT fk_review_reviewer
        FOREIGN KEY (reviewer_id) REFERENCES users (user_id),
    CONSTRAINT chk_review_rating
        CHECK (rating BETWEEN 1 AND 5)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
COLLATE=utf8mb4_0900_ai_ci;
