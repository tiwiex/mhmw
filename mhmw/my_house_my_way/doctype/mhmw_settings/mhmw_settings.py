import frappe
from frappe.model.document import Document


class MHMWSettings(Document):
	pass


def get_settings():
	"""Get MHMW Settings"""
	return frappe.get_single("MHMW Settings")

