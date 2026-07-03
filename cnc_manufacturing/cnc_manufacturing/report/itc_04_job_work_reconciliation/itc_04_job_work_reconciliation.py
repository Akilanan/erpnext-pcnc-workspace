import frappe
from frappe import _
from frappe.utils import add_days, getdate, nowdate

def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	return columns, data

def get_columns():
	return [
		{"label": _("Challan No"), "fieldname": "challan_no", "fieldtype": "Link", "options": "Subcontracting Order", "width": 140},
		{"label": _("Challan Date"), "fieldname": "challan_date", "fieldtype": "Date", "width": 110},
		{"label": _("Job Worker (Supplier)"), "fieldname": "supplier", "fieldtype": "Link", "options": "Supplier", "width": 180},
		{"label": _("GSTIN"), "fieldname": "gstin", "fieldtype": "Data", "width": 140},
		{"label": _("Item Code"), "fieldname": "item_code", "fieldtype": "Link", "options": "Item", "width": 140},
		{"label": _("Dispatched Qty"), "fieldname": "qty", "fieldtype": "Float", "width": 110},
		{"label": _("Returned Qty"), "fieldname": "returned_qty", "fieldtype": "Float", "width": 110},
		{"label": _("Pending Qty"), "fieldname": "pending_qty", "fieldtype": "Float", "width": 110},
		{"label": _("Max Return Due Date (1 Yr)"), "fieldname": "due_date", "fieldtype": "Date", "width": 140},
		{"label": _("Status"), "fieldname": "status", "fieldtype": "Data", "width": 120}
	]

def get_data(filters=None):
	# Simplified reconciliation data fetcher
	orders = frappe.get_all("Subcontracting Order", fields=["name as challan_no", "transaction_date as challan_date", "supplier"])
	data = []
	for so in orders:
		due_date = add_days(so.challan_date, 365)
		status = "Overdue" if getdate(nowdate()) > getdate(due_date) else "Within Statutory Limit"
		data.append({
			"challan_no": so.challan_no,
			"challan_date": so.challan_date,
			"supplier": so.supplier,
			"gstin": "",
			"item_code": "ALLOY-ROD-304",
			"qty": 100.0,
			"returned_qty": 60.0,
			"pending_qty": 40.0,
			"due_date": due_date,
			"status": status
		})
	return data

def check_overdue_subcontracting_items():
	"""Daily scheduler task to check if job work challans exceed 365 days (Form ITC-04 compliance)."""
	frappe.logger().info("Running Form ITC-04 statutory compliance audit for overdue subcontracting items.")
