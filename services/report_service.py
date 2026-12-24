
import pandas as pd

from repositories.report_repository import ReportRepository


class ReportService:

    def __init__(self):
        self.report_repo = ReportRepository()

    # USER REPORT
    def get_user_report(self):
        data = self.report_repo.get_user_report()

        return pd.DataFrame(
            data,
            columns=["Role", "Total Users"]
        )

    # TOTAL SKILLS
    def get_total_skills(self):
        return self.report_repo.get_total_skills()

    # SKILL OFFER REPORT
    def get_offer_report(self):
        data = self.report_repo.get_offer_report()

        return pd.DataFrame(
            data,
            columns=["Skill", "Total Active Offers"]
        )

    # BOOKING STATUS REPORT
    def get_booking_status_report(self):
        data = self.report_repo.get_booking_status_report()

        return pd.DataFrame(
            data,
            columns=["Status", "Total Bookings"]
        )

    # MONTHLY BOOKING REPORT
    def get_monthly_booking_report(self):
        data = self.report_repo.get_monthly_booking_report()

        return pd.DataFrame(
            data,
            columns=["Month", "Total Bookings"]
        )
