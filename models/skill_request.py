
class SkillRequest:

    def __init__(
        self,
        request_id,
        requester_id,
        skill_id,
        description,
        preferred_time,
        status="pending"
    ):
        self.request_id = request_id
        self.requester_id = requester_id
        self.skill_id = skill_id
        self.description = description
        self.preferred_time = preferred_time
        self.status = status

    def display_request(self):
        print("Request ID:", self.request_id)
        print("Requester ID:", self.requester_id)
        print("Skill ID:", self.skill_id)
        print("Description:", self.description)
        print("Preferred Time:", self.preferred_time)
        print("Status:", self.status)

    def accept_request(self):
        if self.status == "pending":
            self.status = "accepted"
            print("Request accepted successfully!")
        else:
            print("Only pending requests can be accepted.")

    def reject_request(self):
        if self.status == "pending":
            self.status = "rejected"
            print("Request rejected successfully!")
        else:
            print("Only pending requests can be rejected.")

    def cancel_request(self):
        if self.status in ["pending", "accepted"]:
            self.status = "cancelled"
            print("Request cancelled successfully!")
        else:
            print("This request cannot be cancelled.")
