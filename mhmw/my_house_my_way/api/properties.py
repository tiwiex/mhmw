import frappe
from frappe import _


@frappe.whitelist(allow_guest=True)
def get_featured_properties(limit=6):
	"""Get featured properties for landing page"""
	try:
		properties = frappe.get_all(
			"MHMW Property",
			filters={
				"is_featured": 1,
				"is_active": 1,
				"property_status": "Active"
			},
			fields=[
				"name",
				"property_title",
				"listing_price",
				"city",
				"county",
				"state",
				"zip_code",
				"bedrooms",
				"bathrooms",
				"square_feet",
				"property_type"
			],
			order_by="listing_date desc",
			limit=limit
		)
		
		# Get primary image for each property
		for property in properties:
			property["primary_image"] = get_property_primary_image(property["name"])
		
		return properties
	except Exception as e:
		frappe.log_error(f"Error fetching featured properties: {str(e)}")
		return []


@frappe.whitelist(allow_guest=True)
def get_statistics():
	"""Get platform statistics"""
	try:
		stats = {
			"total_properties": frappe.db.count(
				"MHMW Property",
				{"is_active": 1, "property_status": "Active"}
			),
			"total_owners": frappe.db.count("MHMW Property Owner"),
			"total_buyers": frappe.db.count("MHMW Property Buyer"),
			"total_cities": len(
				frappe.db.get_all(
					"MHMW Property",
					filters={"is_active": 1},
					fields=["city"],
					distinct=True
				)
			)
		}
		return stats
	except Exception as e:
		frappe.log_error(f"Error fetching statistics: {str(e)}")
		return {
			"total_properties": 0,
			"total_owners": 0,
			"total_buyers": 0,
			"total_cities": 0
		}


def get_property_primary_image(property_name):
	"""Get primary image URL for a property"""
	try:
		property_doc = frappe.get_doc("MHMW Property", property_name)
		if property_doc.property_images:
			# Find primary image or first image
			primary_image = None
			for image in property_doc.property_images:
				if image.is_primary:
					primary_image = image.image
					break
			
			if not primary_image and property_doc.property_images:
				primary_image = property_doc.property_images[0].image
			
			if primary_image:
				return frappe.utils.get_url(primary_image)
	except Exception:
		pass
	
	return None

