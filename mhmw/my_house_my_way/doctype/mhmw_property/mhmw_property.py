import frappe
from frappe.model.document import Document


class MHMWProperty(Document):
	def validate(self):
		"""Validate property data before saving"""
		self.validate_location()
		self.validate_pricing()
		self.set_full_address()
	
	def validate_location(self):
		"""Ensure Texas state for MVP"""
		if self.state and self.state != "Texas":
			frappe.throw("Currently only Texas properties are supported in MVP")
	
	def validate_pricing(self):
		"""Validate listing price"""
		if self.listing_price and self.listing_price <= 0:
			frappe.throw("Listing price must be greater than zero")
	
	def set_full_address(self):
		"""Set full address for display"""
		address_parts = []
		if self.address_line_1:
			address_parts.append(self.address_line_1)
		if self.address_line_2:
			address_parts.append(self.address_line_2)
		if self.city:
			address_parts.append(self.city)
		if self.state:
			address_parts.append(self.state)
		if self.zip_code:
			address_parts.append(self.zip_code)
		
		self.full_address = ", ".join(address_parts) if address_parts else ""
	
	def before_save(self):
		"""Actions before saving"""
		if not self.property_owner:
			# Set current user as owner if not specified
			self.property_owner = frappe.session.user
	
	def on_update(self):
		"""Actions after update"""
		# Trigger AI valuation if price or property details change
		if self.has_value_changed("listing_price") or self.has_value_changed("square_feet"):
			frappe.enqueue(
				"mhmw.my_house_my_way.doctype.mhmw_property.mhmw_property.calculate_ai_valuation",
				property_name=self.name,
				queue="short"
			)


def calculate_ai_valuation(property_name):
	"""Calculate AI valuation for property (placeholder for AI integration)"""
	property_doc = frappe.get_doc("MHMW Property", property_name)
	
	# Placeholder logic - replace with actual AI service integration
	# For now, use a simple calculation based on square feet and price
	if property_doc.square_feet and property_doc.listing_price:
		price_per_sqft = property_doc.listing_price / property_doc.square_feet
		# Simple valuation (can be replaced with AI service)
		estimated_value = property_doc.listing_price * 0.95  # 5% discount as estimate
		
		property_doc.ai_valuation = estimated_value
		property_doc.valuation_confidence = 75  # Placeholder confidence
		property_doc.save(ignore_permissions=True)
	
	frappe.db.commit()

