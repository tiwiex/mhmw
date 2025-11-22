import frappe


def get_context(context):
	"""Add common context for MHMW base template"""
	
	# Get MHMW Settings (single-value DocType)
	# For single DocTypes, get_doc() without name parameter gets the single record
	try:
		settings = frappe.get_doc('MHMW Settings')
		context.settings = settings
	except frappe.DoesNotExistError:
		# Create default settings if they don't exist
		settings = frappe.get_doc({
			'doctype': 'MHMW Settings',
			'app_name': 'My House My Way'
		})
		settings.insert(ignore_permissions=True)
		context.settings = settings
	
	# Get featured properties for footer or navigation
	context.featured_properties = frappe.get_all(
		"MHMW Property",
		filters={
			"is_featured": 1,
			"is_active": 1,
			"property_status": "Active"
		},
		fields=["name", "property_title", "listing_price", "city", "state"],
		limit=5,
		order_by="listing_date desc"
	)
	
	# Check user roles for navigation
	context.is_property_owner = False
	context.is_property_buyer = False
	context.user_full_name = None
	
	if frappe.session.user != 'Guest':
		user_roles = frappe.get_roles(frappe.session.user)
		context.is_property_owner = 'MHMW Property Owner' in user_roles
		context.is_property_buyer = 'MHMW Property Buyer' in user_roles
		# Get user full name
		try:
			context.user_full_name = frappe.utils.get_fullname(frappe.session.user)
		except:
			context.user_full_name = frappe.session.user
	
	# Site-wide statistics (cached)
	context.site_stats = {
		'total_properties': frappe.db.count(
			"MHMW Property",
			{"is_active": 1, "property_status": "Active"}
		),
		'total_owners': frappe.db.count("MHMW Property Owner"),
		'total_buyers': frappe.db.count("MHMW Property Buyer")
	}
	
	return context

