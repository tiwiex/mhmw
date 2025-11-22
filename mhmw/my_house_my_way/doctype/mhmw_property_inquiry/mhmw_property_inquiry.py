import frappe
from frappe.model.document import Document


class MHMWPropertyInquiry(Document):
	def validate(self):
		"""Validate inquiry data"""
		self.validate_email()
		if self.property:
			self.fetch_property_title()
	
	def validate_email(self):
		"""Validate email format"""
		if self.inquirer_email and "@" not in self.inquirer_email:
			frappe.throw("Please enter a valid email address")
	
	def fetch_property_title(self):
		"""Fetch property title from property"""
		if self.property and not self.property_title:
			property_doc = frappe.get_doc("MHMW Property", self.property)
			self.property_title = property_doc.property_title
	
	def before_save(self):
		"""Actions before saving"""
		if not self.inquirer and frappe.session.user != "Guest":
			self.inquirer = frappe.session.user
		
		if not self.inquiry_date:
			from frappe.utils import now
			self.inquiry_date = now()
	
	def on_update(self):
		"""Actions after update"""
		# Update property inquiry count
		if self.property:
			property_doc = frappe.get_doc("MHMW Property", self.property)
			inquiry_count = frappe.db.count("MHMW Property Inquiry", {"property": self.property})
			property_doc.inquiries_count = inquiry_count
			property_doc.save(ignore_permissions=True)
		
		# Send notification to property owner
		if self.inquiry_status == "New" and self.property:
			self.send_notification_to_owner()
	
	def send_notification_to_owner(self):
		"""Send email notification to property owner"""
		property_doc = frappe.get_doc("MHMW Property", self.property)
		if property_doc.owner_contact_email:
			# Placeholder for email notification
			# frappe.sendmail(
			#     recipients=[property_doc.owner_contact_email],
			#     subject=f"New Inquiry for {property_doc.property_title}",
			#     message=f"You have received a new inquiry from {self.inquirer_name}"
			# )
			pass

