import frappe
from frappe.utils import flt

def calculate_cycle_efficiency(doc, method):
	"""Calculates operational efficiency based on actual vs standard cycle time."""
	if doc.total_completed_qty and doc.total_time_in_mins > 0:
		expected_time = flt(doc.total_completed_qty) * flt(doc.time_in_mins)
		if expected_time > 0:
			doc.cycle_efficiency = min(flt((expected_time / flt(doc.total_time_in_mins)) * 100.0, 2), 100.0)

def log_machine_hours(doc, method):
	"""Logs workstation running telemetry upon Job Card submission."""
	if doc.workstation:
		frappe.logger().info(f"Logging machine telemetry for Workstation {doc.workstation} from Job Card {doc.name}")
