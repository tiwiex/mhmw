import frappe
from frappe.model.document import Document


class MHMWPropertyOwner(Document):
	def validate(self):
		"""Validate owner data"""
		if self.user:
			self.fetch_user_details()
	
	def fetch_user_details(self):
		"""Fetch details from linked user"""
		user_doc = frappe.get_doc("User", self.user)
		if not self.full_name:
			self.full_name = user_doc.full_name
		if not self.email:
			self.email = user_doc.email
	
	def on_update(self):
		"""Update statistics after save"""
		self.update_statistics()
	
	def update_statistics(self):
		"""Update owner statistics"""
		if not self.user:
			return
		
		# Count total listings
		total_listings = frappe.db.count("MHMW Property", {"property_owner": self.user})
		
		# Count active listings
		active_listings = frappe.db.count(
			"MHMW Property",
			{"property_owner": self.user, "property_status": "Active", "is_active": 1}
		)
		
		# Count total inquiries
		properties = frappe.get_all("MHMW Property", filters={"property_owner": self.user}, pluck="name")
		total_inquiries = 0
		if properties:
			total_inquiries = frappe.db.count("MHMW Property Inquiry", {"property": ["in", properties]})
		
		# Calculate response rate
		responded_inquiries = 0
		if properties:
			responded_inquiries = frappe.db.count(
				"MHMW Property Inquiry",
				{"property": ["in", properties], "inquiry_status": ["in", ["Responded", "Closed"]]}
			)
		
		response_rate = (responded_inquiries / total_inquiries * 100) if total_inquiries > 0 else 0
		
		self.total_listings = total_listings
		self.active_listings = active_listings
		self.total_inquiries = total_inquiries
		self.response_rate = response_rate

