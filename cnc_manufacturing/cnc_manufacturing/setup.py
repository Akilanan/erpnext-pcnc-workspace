import frappe
from cnc_manufacturing.custom_fields.setup_custom_fields import create_custom_fields

def after_install():
	"""Post-install tasks for CNC Manufacturing app."""
	create_custom_fields()
	frappe.db.commit()
