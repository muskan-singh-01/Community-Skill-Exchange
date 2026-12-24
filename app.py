
import streamlit as st
from datetime import date, time

from services.auth_service import AuthService
from services.skill_service import SkillService
from services.booking_service import BookingService
from services.review_service import ReviewService
from repositories.user_repository import UserRepository
from services.admin_service import AdminService
from services.report_service import ReportService

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Community Skill Exchange",
    page_icon="🤝",
    layout="wide"
)


# ==================================================
# INITIALIZE SERVICES
# ==================================================

auth_service = AuthService()
skill_service = SkillService()
booking_service = BookingService()
review_service = ReviewService()
user_repository = UserRepository()
admin_service = AdminService()
report_service = ReportService()


# ==================================================
# SESSION STATE
# ==================================================

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "user" not in st.session_state:
    st.session_state.user = None


def navigate(page):
    st.session_state.page = page


# ==================================================
# SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("🤝 Community Skill Exchange")

if st.session_state.user is None:

    menu = [
        "Home",
        "About Us",
        "Explore Skills",
        "Login",
        "Register"
    ]

else:

    menu = [
        "Dashboard",
        "Offer a Skill",
        "Find a Skill",
        "My Requests",
        "Teacher Requests",
        "Book a Session",
        "My Bookings",
        "Review & Rating",
        "My Reviews",
        "Explore Skills",
        "About Us",
        "Logout"
    ]

    if st.session_state.user.get("role") == "admin":
        menu.insert(1, "Admin Panel")


for item in menu:

    if st.sidebar.button(item, width="stretch"):
        navigate(item)
        st.rerun()


# ==================================================
# ADMIN ACCESS SECURITY
# ==================================================

if st.session_state.page == "Admin Panel":

    if (
        st.session_state.user is None
        or st.session_state.user.get("role") != "admin"
    ):

        st.error("Access Denied! Admin permission required.")

        st.session_state.page = (
            "Dashboard"
            if st.session_state.user is not None
            else "Home"
        )

        st.rerun()


# ==================================================
# HOME PAGE
# ==================================================

if st.session_state.page == "Home":

    st.title("🤝 Community Help & Skill Exchange")
    st.subheader("Learn Together. Grow Together.")

    st.write(
        "A platform where community members "
        "can teach, learn and share their skills."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("📚 Learn")
        st.write("Find people who can teach you new skills.")

    with col2:
        st.subheader("🎓 Teach")
        st.write("Share your knowledge with others.")

    with col3:
        st.subheader("🤝 Connect")
        st.write("Build connections within your community.")

    st.divider()
    st.subheader("How It Works")

    st.write("1. Register your account.")
    st.write("2. Offer a skill or find a skill.")
    st.write("3. Connect with community members.")
    st.write("4. Learn and grow together.")


# ==================================================
# ABOUT US
# ==================================================

elif st.session_state.page == "About Us":

    st.title("About Community Skill Exchange")

    st.subheader("Our Mission")

    st.write(
        "Our mission is to build a learning community "
        "where people can share knowledge, teach skills "
        "and learn from each other."
    )

    st.subheader("Our Vision")

    st.write(
        "We aim to create a community where learning "
        "is accessible to everyone."
    )

    st.subheader("Platform Features")

    st.write("- User Registration and Login")
    st.write("- Offer Skills")
    st.write("- Find Skills")
    st.write("- Create Learning Requests")
    st.write("- Teacher Request Management")
    st.write("- Booking and Reviews")
    st.write("- Admin Panel")

    st.subheader("Technologies Used")

    st.write(
        "Python, OOP, MySQL, Streamlit, Pandas and bcrypt."
    )


# ==================================================
# REGISTER
# ==================================================

elif st.session_state.page == "Register":

    st.title("Create Your Account")

    with st.form("register_form"):

        full_name = st.text_input("Full Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone Number")

        password = st.text_input(
            "Password",
            type="password"
        )

        submit = st.form_submit_button("Register")

        if submit:

            try:

                user_id = auth_service.register_user(
                    full_name,
                    email,
                    phone,
                    password
                )

                st.success("Registration successful!")
                st.info("Please login now.")

                navigate("Login")

            except Exception as e:
                st.error(str(e))


# ==================================================
# LOGIN
# ==================================================

elif st.session_state.page == "Login":

    st.title("Login to Your Account")

    with st.form("login_form"):

        email = st.text_input("Email")

        password = st.text_input(
            "Password",
            type="password"
        )

        submit = st.form_submit_button("Login")

        if submit:

            try:

                user = auth_service.login_user(
                    email,
                    password
                )

                st.session_state.user = user

                st.success("Login successful!")

                navigate("Dashboard")
                st.rerun()

            except Exception as e:
                st.error(str(e))


# ==================================================
# DASHBOARD
# ==================================================

elif st.session_state.page == "Dashboard":

    if st.session_state.user is None:

        st.warning("Please login first.")

    else:

        user = st.session_state.user
        user_id = user["user_id"]

        st.title("🤝 My Dashboard")
        st.subheader(f"Welcome back, {user['full_name']}! 👋")
        st.caption("Your learning and teaching activity at a glance.")

        try:

            active_offers = skill_service.get_all_active_offers()
            my_requests = skill_service.get_requests_by_user(user_id)
            my_bookings = booking_service.get_bookings_for_user(user_id)

            average_rating, total_received = (
                review_service.get_average_rating(user_id)
            )

            total_active_offers = len(active_offers or [])
            total_requests = len(my_requests or [])
            total_bookings = len(my_bookings or [])

            average_rating_value = (
                f"{float(average_rating):.1f}/5"
                if average_rating is not None else "—"
            )

            st.divider()
            st.subheader("📊 Platform & Your Activity")

            metric1, metric2, metric3, metric4 = st.columns(4)

            with metric1:
                st.metric("Active Skill Offers", total_active_offers)

            with metric2:
                st.metric("My Learning Requests", total_requests)

            with metric3:
                st.metric("My Bookings", total_bookings)

            with metric4:
                st.metric(
                    "My Average Rating",
                    average_rating_value,
                    help=f"Based on {total_received or 0} reviews received."
                )

            st.caption(
                "Active Skill Offers is the total number of active offers "
                "available across the community. The other counts are yours."
            )

            st.divider()
            st.subheader("📌 Booking Overview")

            scheduled_count = sum(
                1 for booking in (my_bookings or [])
                if str(booking[7]).lower() == "scheduled"
            )

            completed_count = sum(
                1 for booking in (my_bookings or [])
                if str(booking[7]).lower() == "completed"
            )

            cancelled_count = sum(
                1 for booking in (my_bookings or [])
                if str(booking[7]).lower() == "cancelled"
            )

            booking_col1, booking_col2, booking_col3 = st.columns(3)

            with booking_col1:
                st.metric("🗓️ Scheduled", scheduled_count)

            with booking_col2:
                st.metric("✅ Completed", completed_count)

            with booking_col3:
                st.metric("❌ Cancelled", cancelled_count)

            st.divider()
            st.subheader("⚡ Quick Actions")

            action1, action2, action3 = st.columns(3)

            with action1:
                if st.button("🎓 Offer a Skill", width="stretch"):
                    navigate("Offer a Skill")
                    st.rerun()

            with action2:
                if st.button("🔍 Find a Skill", width="stretch"):
                    navigate("Find a Skill")
                    st.rerun()

            with action3:
                if st.button("📅 My Bookings", width="stretch"):
                    navigate("My Bookings")
                    st.rerun()

            st.divider()

            with st.expander("👤 View Profile Details"):

                profile_col1, profile_col2 = st.columns(2)

                with profile_col1:
                    st.write(f"**Name:** {user['full_name']}")
                    st.write(f"**User ID:** {user['user_id']}")

                with profile_col2:
                    st.write(f"**Email:** {user['email']}")
                    st.write(f"**Phone:** {user['phone']}")

        except Exception as e:
            st.error(f"Could not load dashboard details: {e}")



# ==================================================
# ADMIN PANEL WITH ROLE, PROFILE & REPORTS
# ==================================================

elif st.session_state.page == "Admin Panel":

    st.title("🛡️ Admin Panel")
    st.caption("Manage users and monitor community activities.")

    if (
        st.session_state.user is None
        or st.session_state.user.get("role") != "admin"
    ):
        st.error("You are not authorized to access this page.")

    else:
        try:
            users = user_repository.get_all_users() or []
            current_admin_id = st.session_state.user["user_id"]

            # ==================================================
            # USER STATISTICS
            # ==================================================

            total_users = len(users)

            admin_users = [
                user for user in users
                if str(user[4]).lower() == "admin"
            ]

            normal_users = [
                user for user in users
                if str(user[4]).lower() == "resident"
            ]

            st.divider()
            st.subheader("📊 User Statistics")

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Users", total_users)
            col2.metric("Admin Users", len(admin_users))
            col3.metric("Community Members", len(normal_users))

            # ==================================================
            # REGISTERED USERS
            # ==================================================

            st.divider()
            st.subheader("👥 Registered Users")

            search_text = st.text_input(
                "Search user",
                placeholder="Search by name or email..."
            )

            role_filter = st.selectbox(
                "Filter by role",
                ["All", "Admin", "Resident"]
            )

            filtered_users = []

            for user in users:

                user_id, full_name, email, phone, role = user

                if role_filter == "Admin" and str(role).lower() != "admin":
                    continue

                if role_filter == "Resident" and str(role).lower() != "resident":
                    continue

                search_value = search_text.strip().lower()

                if search_value and (
                    search_value not in str(full_name).lower()
                    and search_value not in str(email).lower()
                ):
                    continue

                filtered_users.append(user)

            st.write(f"**Showing {len(filtered_users)} users**")

            if filtered_users:

                user_display_data = [
                    {
                        "User ID": user[0],
                        "Full Name": user[1],
                        "Email": user[2],
                        "Phone": user[3],
                        "Role": str(user[4]).title()
                    }
                    for user in filtered_users
                ]

                st.dataframe(
                    user_display_data,
                    width="stretch",
                    hide_index=True
                )

            else:
                st.info("No users found.")

            # ==================================================
            # ROLE MANAGEMENT
            # ==================================================

            st.divider()
            st.subheader("🔐 User Role Management")

            eligible_users = [
                user for user in users
                if user[0] != current_admin_id
            ]

            if eligible_users:

                user_options = {
                    f"{user[1]} | {user[2]} | ID: {user[0]}": user
                    for user in eligible_users
                }

                with st.form("role_management_form"):

                    selected_label = st.selectbox(
                        "Select User",
                        list(user_options.keys())
                    )

                    selected_user = user_options[selected_label]

                    st.write(
                        f"Current Role: **{str(selected_user[4]).title()}**"
                    )

                    new_role = st.selectbox(
                        "Select New Role",
                        ["Resident", "Admin"]
                    )

                    confirm_change = st.checkbox(
                        "Confirm role change"
                    )

                    update_role = st.form_submit_button(
                        "Update User Role",
                        width="stretch"
                    )

                    if update_role:

                        if not confirm_change:
                            st.warning("Please confirm the role change.")

                        else:
                            try:
                                admin_service.update_user_role(
                                    current_admin_id,
                                    selected_user[0],
                                    new_role.lower()
                                )

                                st.success("User role updated successfully!")
                                st.rerun()

                            except Exception as e:
                                st.error(str(e))

            else:
                st.info("No other users available.")

            # ==================================================
            # PROFILE MANAGEMENT
            # ==================================================

            st.divider()
            st.subheader("👤 User Profile Management")

            profile_options = {
                f"{user[1]} | {user[2]} | ID: {user[0]}": user
                for user in users
                if user[0] != current_admin_id
            }

            if not profile_options:

                st.info("No other user profiles available.")

            else:

                selected_profile_label = st.selectbox(
                    "Select user profile",
                    list(profile_options.keys()),
                    key="profile_selection"
                )

                selected_profile = profile_options[selected_profile_label]
                profile_id = selected_profile[0]

                st.write(f"**Name:** {selected_profile[1]}")
                st.write(f"**Email:** {selected_profile[2]}")
                st.write(f"**Current Phone:** {selected_profile[3]}")
                st.write(f"**Role:** {str(selected_profile[4]).title()}")

                # UPDATE PHONE
                st.subheader("📱 Update Phone Number")

                with st.form("update_phone_form"):

                    new_phone = st.text_input(
                        "Enter new phone number",
                        value=str(selected_profile[3] or "")
                    )

                    confirm_phone = st.checkbox(
                        "I confirm this phone number update."
                    )

                    update_phone_button = st.form_submit_button(
                        "Update Phone Number"
                    )

                    if update_phone_button:

                        if not confirm_phone:
                            st.warning("Please confirm the update.")

                        elif not new_phone.strip():
                            st.error("Phone number cannot be empty.")

                        else:
                            try:
                                result = user_repository.update_phone(
                                    profile_id,
                                    new_phone.strip()
                                )

                                if result:
                                    st.success(
                                        "Phone number updated successfully!"
                                    )
                                    st.rerun()
                                else:
                                    st.warning("No changes were made.")

                            except Exception as e:
                                st.error(
                                    f"Could not update phone number: {e}"
                                )

                # DELETE USER
                st.divider()
                st.subheader("🗑️ Delete User Account")

                st.warning(
                    "Deleting an account may be restricted if related "
                    "bookings, requests or reviews exist."
                )

                selected_is_admin = (
                    str(selected_profile[4]).lower() == "admin"
                )

                if selected_is_admin:

                    st.info(
                        "Deleting another admin account is disabled."
                    )

                else:

                    with st.form("delete_user_form"):

                        confirm_delete = st.checkbox(
                            f"I confirm deletion of {selected_profile[1]}'s account."
                        )

                        delete_button = st.form_submit_button(
                            "Delete User Account"
                        )

                        if delete_button:

                            if not confirm_delete:
                                st.warning(
                                    "Please confirm before deleting the account."
                                )

                            else:
                                try:
                                    result = user_repository.delete_user(
                                        profile_id
                                    )

                                    if result:
                                        st.success(
                                            "User account deleted successfully!"
                                        )
                                        st.rerun()

                                    else:
                                        st.warning(
                                            "User account was not found."
                                        )

                                except Exception as e:
                                    st.error(
                                        "Account could not be deleted. "
                                        "Related database records may exist. "
                                        f"Database message: {e}"
                                    )

            # ==================================================
            # REPORTS & ANALYTICS
            # ==================================================

            st.divider()
            st.title("📈 Reports & Analytics")

            report_tabs = st.tabs([
                "Overview",
                "Skills Report",
                "Booking Report"
            ])

            # OVERVIEW
            with report_tabs[0]:

                total_skills = report_service.get_total_skills()

                user_report = report_service.get_user_report()

                active_offers_report = report_service.get_offer_report()

                total_active_offers = (
                    int(active_offers_report["Total Active Offers"].sum())
                    if not active_offers_report.empty else 0
                )

                booking_df = report_service.get_booking_status_report()

                total_bookings = (
                    int(booking_df["Total Bookings"].sum())
                    if not booking_df.empty else 0
                )

                metric1, metric2, metric3 = st.columns(3)

                metric1.metric("Total Skills", total_skills)
                metric2.metric("Active Offers", total_active_offers)
                metric3.metric("Total Bookings", total_bookings)

                st.subheader("👥 User Role Distribution")

                if not user_report.empty:

                    st.dataframe(
                        user_report,
                        width="stretch",
                        hide_index=True
                    )

                    st.bar_chart(
                        user_report.set_index("Role")["Total Users"]
                    )

                else:
                    st.info("No user data available.")

            # SKILLS REPORT
            with report_tabs[1]:

                st.subheader("📚 Active Skill Offers")

                offers_df = report_service.get_offer_report()

                if not offers_df.empty:

                    st.dataframe(
                        offers_df,
                        width="stretch",
                        hide_index=True
                    )

                    st.bar_chart(
                        offers_df.set_index("Skill")["Total Active Offers"]
                    )

                else:
                    st.info("No skill offer data available.")

            # BOOKING REPORT
            with report_tabs[2]:

                st.subheader("📅 Booking Status Distribution")

                booking_df = report_service.get_booking_status_report()

                if not booking_df.empty:

                    st.dataframe(
                        booking_df,
                        width="stretch",
                        hide_index=True
                    )

                    st.bar_chart(
                        booking_df.set_index("Status")["Total Bookings"]
                    )

                else:
                    st.info("No booking data available.")

                st.divider()
                st.subheader("📆 Monthly Booking Trends")

                monthly_df = report_service.get_monthly_booking_report()

                if not monthly_df.empty:

                    st.dataframe(
                        monthly_df,
                        width="stretch",
                        hide_index=True
                    )

                    st.bar_chart(
                        monthly_df.set_index("Month")["Total Bookings"]
                    )

                else:
                    st.info("No monthly booking data available.")

            st.divider()

            st.info(
                "Only admins can manage user profiles, roles and reports."
            )

        except Exception as e:

            st.error(f"Could not load Admin Panel: {e}")

# ==================================================
# OFFER A SKILL
# ==================================================

elif st.session_state.page == "Offer a Skill":

    if st.session_state.user is None:

        st.warning("Please login first.")

    else:

        st.title("🎓 Offer Your Skill")

        skills = skill_service.get_all_skills()

        if not skills:

            st.warning("No skills available.")

        else:

            skill_options = {
                skill[1]: skill[0]
                for skill in skills
            }

            with st.form("offer_skill_form"):

                selected_skill = st.selectbox(
                    "Select Skill",
                    list(skill_options.keys())
                )

                description = st.text_area(
                    "Describe what you can teach"
                )

                experience = st.number_input(
                    "Experience (Years)",
                    min_value=0,
                    step=1
                )

                availability = st.selectbox(
                    "Availability",
                    [
                        "Morning",
                        "Afternoon",
                        "Evening",
                        "Weekend",
                        "Flexible"
                    ]
                )

                submit = st.form_submit_button("Create Skill Offer")

                if submit:

                    try:

                        offer_id = skill_service.create({

                            "provider_id": st.session_state.user["user_id"],
                            "skill_id": skill_options[selected_skill],
                            "description": description,
                            "experience_years": experience,
                            "availability": availability

                        })

                        st.success(
                            f"Skill offer created successfully! "
                            f"Offer ID: {offer_id}"
                        )

                    except Exception as e:
                        st.error(str(e))


# ==================================================
# EXPLORE SKILLS
# ==================================================

elif st.session_state.page == "Explore Skills":

    st.title("🔍 Explore Available Skills")

    offers = skill_service.get_all_active_offers()

    search = st.text_input(
        "Search by skill name",
        placeholder="Example: Python, Excel, SQL"
    )

    filtered_offers = [
        offer for offer in offers
        if search.strip().lower() in str(offer[2]).lower()
    ]

    if not filtered_offers:

        st.info("No matching skill offers found.")

    else:

        for offer in filtered_offers:

            with st.container(border=True):

                st.subheader(f"💡 {offer[2]}")
                st.write(f"**Teacher:** {offer[1]}")
                st.write(f"**Description:** {offer[3]}")

                st.metric("Experience", f"{offer[4]} years")

                st.write(
                    f"**Availability:** {offer[5] or 'Not specified'}"
                )


# ==================================================
# FIND A SKILL
# ==================================================

elif st.session_state.page == "Find a Skill":

    if st.session_state.user is None:

        st.warning("Please login first.")

    else:

        st.title("🔍 Find a Skill")

        st.write(
            "Select the skill you want to learn "
            "and create a learning request."
        )

        skills = skill_service.get_all_skills()

        if not skills:

            st.warning("No skills available.")

        else:

            skill_options = {
                skill[1]: skill[0]
                for skill in skills
            }

            st.subheader("Create Learning Request")

            with st.form("skill_request_form"):

                selected_skill = st.selectbox(
                    "Which skill do you want to learn?",
                    list(skill_options.keys())
                )

                description = st.text_area(
                    "What do you want to learn?",
                    placeholder="I want to learn Python from basics."
                )

                preferred_time = st.selectbox(
                    "Preferred Learning Time",
                    [
                        "Morning",
                        "Afternoon",
                        "Evening",
                        "Weekend",
                        "Flexible"
                    ]
                )

                submit = st.form_submit_button("Create Learning Request")

                if submit:

                    try:

                        request_id = skill_service.create_request({

                            "requester_id": st.session_state.user["user_id"],
                            "skill_id": skill_options[selected_skill],
                            "description": description,
                            "preferred_time": preferred_time

                        })

                        st.success(
                            f"Learning request created successfully! "
                            f"Request ID: {request_id}"
                        )

                    except Exception as e:
                        st.error(str(e))

            st.divider()
            st.subheader("Available Teachers")

            selected_teacher_skill = st.selectbox(
                "Find teachers for a skill",
                list(skill_options.keys()),
                key="teacher_search"
            )

            all_offers = skill_service.get_all_active_offers()

            matching_offers = [
                offer for offer in all_offers
                if str(offer[2]).strip().lower()
                == selected_teacher_skill.strip().lower()
            ]

            if matching_offers:

                for offer in matching_offers:

                    with st.container(border=True):

                        st.subheader(f"🎓 {offer[2]}")
                        st.write(f"**Teacher:** {offer[1]}")
                        st.write(f"**Description:** {offer[3]}")
                        st.write(f"**Experience:** {offer[4]} years")

                        st.write(
                            f"**Availability:** {offer[5] or 'Not specified'}"
                        )

            else:

                st.info(
                    "No active teacher found for this skill yet."
                )


# ==================================================
# MY REQUESTS
# ==================================================

elif st.session_state.page == "My Requests":

    if st.session_state.user is None:

        st.warning("Please login first.")

    else:

        st.title("📋 My Learning Requests")

        user_id = st.session_state.user["user_id"]

        try:

            requests = skill_service.get_requests_by_user(user_id)

            if not requests:

                st.info("You have not created any learning requests yet.")

            else:

                st.write(f"Total Requests: **{len(requests)}**")

                for request in requests:

                    request_id = request[0]
                    requester_name = request[1]
                    skill_name = request[2]
                    description = request[3]
                    preferred_time = request[4]
                    status = request[5]

                    with st.container(border=True):

                        st.subheader(f"📚 {skill_name}")

                        col1, col2 = st.columns(2)

                        with col1:
                            st.write(f"**Request ID:** {request_id}")
                            st.write(f"**Requested By:** {requester_name}")
                            st.write(f"**Preferred Time:** {preferred_time}")

                        with col2:

                            if status.lower() == "pending":
                                st.warning(f"Status: {status.title()}")

                            elif status.lower() == "accepted":
                                st.success(f"Status: {status.title()}")

                            else:
                                st.info(f"Status: {status.title()}")

                        st.write(f"**Learning Goal:** {description}")

        except Exception as e:
            st.error(str(e))


# ==================================================
# TEACHER REQUESTS
# ==================================================

elif st.session_state.page == "Teacher Requests":

    if st.session_state.user is None:

        st.warning("Please login first.")

    else:

        st.title("📨 Teacher Requests")

        provider_id = st.session_state.user["user_id"]

        try:

            requests = skill_service.get_matching_requests_for_provider(
                provider_id
            )

            if not requests:

                st.info(
                    "No matching learning requests found for your skills."
                )

            else:

                pending_requests = [
                    request for request in requests
                    if request[6] == "pending"
                ]

                st.write(
                    f"Total Matching Requests: **{len(requests)}**"
                )

                st.write(
                    f"Pending Requests: **{len(pending_requests)}**"
                )

                for request in requests:

                    request_id = request[0]
                    learner_name = request[2]
                    skill_name = request[3]
                    description = request[4]
                    preferred_time = request[5]
                    status = request[6]

                    with st.container(border=True):

                        st.subheader(f"📚 {skill_name}")

                        st.write(f"**Request ID:** {request_id}")
                        st.write(f"**Learner:** {learner_name}")
                        st.write(f"**Learning Goal:** {description}")
                        st.write(f"**Preferred Time:** {preferred_time}")

                        if status == "pending":

                            st.warning("Status: Pending")

                            col1, col2 = st.columns(2)

                            with col1:

                                if st.button(
                                    "✅ Accept Request",
                                    key=f"accept_{request_id}"
                                ):

                                    try:

                                        skill_service.update_request_status(
                                            request_id,
                                            provider_id,
                                            "accepted"
                                        )

                                        st.success("Request accepted!")
                                        st.rerun()

                                    except Exception as e:
                                        st.error(str(e))

                            with col2:

                                if st.button(
                                    "❌ Reject Request",
                                    key=f"reject_{request_id}"
                                ):

                                    try:

                                        skill_service.update_request_status(
                                            request_id,
                                            provider_id,
                                            "rejected"
                                        )

                                        st.success("Request rejected!")
                                        st.rerun()

                                    except Exception as e:
                                        st.error(str(e))

                        elif status == "accepted":

                            st.success("Status: Accepted")

                        elif status == "rejected":

                            st.error("Status: Rejected")

                        else:

                            st.info(f"Status: {status.title()}")

        except Exception as e:
            st.error(str(e))


# ==================================================
# BOOK A SESSION
# ==================================================

elif st.session_state.page == "Book a Session":

    if st.session_state.user is None:

        st.warning("Please login first.")

    else:

        st.title("📅 Book a Learning Session")

        learner_id = st.session_state.user["user_id"]

        try:

            requests = skill_service.get_requests_by_user(learner_id)

            accepted_requests = [
                request for request in requests
                if str(request[5]).lower() == "accepted"
            ]

            if not accepted_requests:

                st.info(
                    "You do not have any accepted requests yet. "
                    "A teacher must accept your request before booking."
                )

            else:

                request_options = {
                    f"Request #{request[0]} | {request[2]}": request
                    for request in accepted_requests
                }

                with st.form("booking_form"):

                    selected_request_label = st.selectbox(
                        "Select your accepted learning request",
                        list(request_options.keys())
                    )

                    selected_request = request_options[selected_request_label]
                    request_id = selected_request[0]

                    offers = booking_service.get_offers_for_request(
                        request_id,
                        learner_id
                    )

                    if offers:

                        offer_options = {
                            (
                                f"{offer[2]} | {offer[3]} | "
                                f"{offer[5]} years experience"
                            ): offer
                            for offer in offers
                        }

                        selected_offer_label = st.selectbox(
                            "Choose your teacher",
                            list(offer_options.keys())
                        )

                        session_date = st.date_input(
                            "Session Date",
                            min_value=date.today(),
                            value=date.today()
                        )

                        start_time = st.time_input(
                            "Start Time",
                            value=time(10, 0)
                        )

                        end_time = st.time_input(
                            "End Time",
                            value=time(11, 0)
                        )

                        submit_booking = st.form_submit_button(
                            "Confirm Booking",
                            width="stretch"
                        )

                        if submit_booking:

                            selected_offer = offer_options[selected_offer_label]

                            try:

                                booking_id = booking_service.create_booking({

                                    "request_id": request_id,
                                    "offer_id": selected_offer[0],
                                    "learner_id": learner_id,
                                    "session_date": session_date.isoformat(),
                                    "start_time": start_time.strftime("%H:%M"),
                                    "end_time": end_time.strftime("%H:%M")

                                })

                                st.success(
                                    f"Booking confirmed successfully! "
                                    f"Booking ID: {booking_id}"
                                )

                            except Exception as e:
                                st.error(str(e))

                    else:

                        st.warning(
                            "No eligible active teacher offer was found "
                            "for this accepted request."
                        )

        except Exception as e:
            st.error(f"Could not load booking details: {e}")


# ==================================================
# MY BOOKINGS
# ==================================================

elif st.session_state.page == "My Bookings":

    if st.session_state.user is None:

        st.warning("Please login first.")

    else:

        st.title("🗓️ My Bookings")

        current_user_id = st.session_state.user["user_id"]

        try:

            bookings = booking_service.get_bookings_for_user(
                current_user_id
            )

            if not bookings:

                st.info("You do not have any bookings yet.")

            else:

                st.write(f"Total Bookings: **{len(bookings)}**")

                for booking in bookings:

                    booking_id = booking[0]
                    booking_status = str(booking[7]).lower()

                    with st.container(border=True):

                        st.subheader(
                            f"Booking #{booking_id} — {booking[3]}"
                        )

                        col1, col2 = st.columns(2)

                        with col1:
                            st.write(f"**Learner:** {booking[1]}")
                            st.write(f"**Teacher:** {booking[2]}")
                            st.write(f"**Date:** {booking[4]}")

                        with col2:
                            st.write(f"**Start:** {booking[5]}")
                            st.write(f"**End:** {booking[6]}")
                            st.write(
                                f"**Status:** {booking_status.title()}"
                            )

                        if booking_status == "scheduled":

                            st.caption(
                                "You can cancel this booking or mark the "
                                "session as completed."
                            )

                            action_col1, action_col2 = st.columns(2)

                            with action_col1:

                                if st.button(
                                    "❌ Cancel Booking",
                                    key=f"cancel_booking_{booking_id}",
                                    width="stretch"
                                ):

                                    try:

                                        booking_service.update_booking_status(
                                            booking_id,
                                            current_user_id,
                                            "cancelled"
                                        )

                                        st.success("Booking cancelled.")
                                        st.rerun()

                                    except Exception as e:
                                        st.error(str(e))

                            with action_col2:

                                if st.button(
                                    "✅ Mark as Completed",
                                    key=f"complete_booking_{booking_id}",
                                    width="stretch"
                                ):

                                    try:

                                        booking_service.update_booking_status(
                                            booking_id,
                                            current_user_id,
                                            "completed"
                                        )

                                        st.success(
                                            "Session marked as completed."
                                        )

                                        st.rerun()

                                    except Exception as e:
                                        st.error(str(e))

                        elif booking_status == "completed":

                            st.success("This session has been completed.")

                        elif booking_status == "cancelled":

                            st.error("This booking has been cancelled.")

                        else:

                            st.info(
                                f"Current booking status: "
                                f"{booking_status.title()}"
                            )

        except Exception as e:
            st.error(f"Could not load bookings: {e}")


# ==================================================
# REVIEW & RATING
# ==================================================

elif st.session_state.page == "Review & Rating":

    if st.session_state.user is None:

        st.warning("Please login first.")

    else:

        st.title("⭐ Review & Rating")

        current_user_id = st.session_state.user["user_id"]

        try:

            bookings = booking_service.get_bookings_for_user(
                current_user_id
            )

            completed_bookings = [
                booking for booking in bookings
                if str(booking[7]).lower() == "completed"
            ]

            if not completed_bookings:

                st.info(
                    "You do not have any completed bookings to review yet."
                )

            else:

                st.write(
                    "Select a completed session and share your experience. "
                    "Both participants can review each other once."
                )

                booking_options = {
                    f"Booking #{booking[0]} | {booking[3]} | "
                    f"Learner: {booking[1]} | Teacher: {booking[2]}": booking
                    for booking in completed_bookings
                }

                with st.form("submit_review_form"):

                    selected_label = st.selectbox(
                        "Select completed booking",
                        list(booking_options.keys())
                    )

                    selected_booking = booking_options[selected_label]

                    rating = st.select_slider(
                        "Your rating",
                        options=[1, 2, 3, 4, 5],
                        value=5,
                        format_func=lambda value: "⭐" * value
                    )

                    comment = st.text_area(
                        "Feedback",
                        placeholder="Share your learning experience..."
                    )

                    submit_review = st.form_submit_button(
                        "Submit Review",
                        width="stretch"
                    )

                    if submit_review:

                        try:

                            review_id = review_service.submit_review(
                                selected_booking[0],
                                current_user_id,
                                rating,
                                comment
                            )

                            st.success(
                                f"Review submitted successfully! "
                                f"Review ID: {review_id}"
                            )

                            st.rerun()

                        except Exception as e:
                            st.error(str(e))

        except Exception as e:
            st.error(f"Could not load review options: {e}")


# ==================================================
# MY REVIEWS
# ==================================================

elif st.session_state.page == "My Reviews":

    if st.session_state.user is None:

        st.warning("Please login first.")

    else:

        st.title("⭐ My Reviews")

        current_user_id = st.session_state.user["user_id"]

        try:

            average_rating, total_received = (
                review_service.get_average_rating(current_user_id)
            )

            reviews_given = (
                review_service.get_reviews_given_by_user(current_user_id)
            )

            reviews_received = (
                review_service.get_reviews_received_by_user(current_user_id)
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Average Rating",
                    f"{float(average_rating):.1f} / 5"
                    if average_rating is not None else "No ratings yet"
                )

            with col2:
                st.metric("Reviews Received", total_received or 0)

            with col3:
                st.metric("Reviews Given", len(reviews_given))

            st.divider()

            given_tab, received_tab = st.tabs(
                ["📝 Reviews Given", "⭐ Reviews Received"]
            )

            with given_tab:

                st.subheader("Reviews you have given")

                if not reviews_given:

                    st.info("You have not given any reviews yet.")

                else:

                    for review in reviews_given:

                        with st.container(border=True):

                            st.subheader(f"Booking #{review[1]}")
                            st.write(f"**To:** {review[3]}")

                            st.write(
                                f"**Rating:** {'⭐' * review[4]} "
                                f"({review[4]}/5)"
                            )

                            st.write(
                                f"**Your feedback:** "
                                f"{review[5] or 'No comment provided.'}"
                            )

            with received_tab:

                st.subheader("Reviews you have received")

                if not reviews_received:

                    st.info("You have not received any reviews yet.")

                else:

                    for review in reviews_received:

                        with st.container(border=True):

                            st.subheader(f"Booking #{review[1]}")
                            st.write(f"**From:** {review[2]}")

                            st.write(
                                f"**Rating:** {'⭐' * review[4]} "
                                f"({review[4]}/5)"
                            )

                            st.write(
                                f"**Feedback:** "
                                f"{review[5] or 'No comment provided.'}"
                            )

        except Exception as e:
            st.error(f"Could not load reviews: {e}")


# ==================================================
# LOGOUT
# ==================================================

elif st.session_state.page == "Logout":

    st.session_state.user = None
    st.session_state.page = "Home"

    st.success("You have been logged out.")

    st.rerun()
