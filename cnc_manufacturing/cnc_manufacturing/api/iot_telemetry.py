import frappe
from frappe import _
from frappe.utils import now_datetime

@frappe.whitelist(allow_guest=False)
def ingest_telemetry(machine_id, spindle_rpm=0, temperature_c=0.0, feed_rate=0.0, status="Idle", alarm_code=None):
	"""
	Ingests real-time IoT / SCADA telemetry from CNC machines via REST API.
	Supports MTConnect / OPC-UA bridge clients.
	"""
	if not machine_id:
		frappe.throw(_("Machine ID is required for telemetry ingestion."))

	doc = frappe.get_doc({
		"doctype": "CNC Machine Telemetry",
		"machine": machine_id,
		"timestamp": now_datetime(),
		"spindle_rpm": float(spindle_rpm),
		"temperature_c": float(temperature_c),
		"feed_rate": float(feed_rate),
		"status": status,
		"alarm_code": alarm_code
	})
	doc.insert(ignore_permissions=True)

	# If high temperature or critical alarm, create automated maintenance notification
	if float(temperature_c) > 85.0 or alarm_code:
		frappe.log_error(
			title=f"CNC Alarm / High Temp Alert: {machine_id}",
			message=f"Status: {status}, Temp: {temperature_c}°C, Alarm: {alarm_code}"
		)

	return {"status": "success", "docname": doc.name}
