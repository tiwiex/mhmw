import frappe
from frappe.model.document import Document


class MHMWPropertyBuyer(Document):
	def validate(self):
		"""Validate buyer data"""
		if self.user:
			self.fetch_user_details()
		self.validate_price_range()
	
	def fetch_user_details(self):
		"""Fetch details from linked user"""
		user_doc = frappe.get_doc("User", self.user)
		if not self.full_name:
			self.full_name = user_doc.full_name
		if not self.email:
			self.email = user_doc.email
	
	def validate_price_range(self):
		"""Validate price range"""
		if self.min_price and self.max_price and self.min_price > self.max_price:
			frappe.throw("Minimum price cannot be greater than maximum price")
	
	def on_update(self):
		"""Update statistics after save"""
		self.update_statistics()
	
	def update_statistics(self):
		"""Update buyer statistics"""
		if not self.user:
			return
		
		# Count saved properties (if we implement a saved properties feature)
		# For now, placeholder
		# saved_properties = frappe.db.count("MHMW Saved Property", {"buyer": self.user})
		
		# Count total inquiries
		total_inquiries = frappe.db.count("MHMW Property Inquiry", {"inquirer": self.user})
		
		self.total_inquiries = total_inquiries
		# self.saved_properties = saved_properties

