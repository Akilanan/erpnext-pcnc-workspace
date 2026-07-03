app_name = "cnc_manufacturing"
app_title = "CNC Manufacturing"
app_publisher = "CNC Team"
app_description = "ERPNext Customization for Precision CNC Machining & Manufacturing Companies"
app_email = "info@cnccompany.com"
app_license = "mit"

# Includes in <head>
# ------------------

# After Install Hook
after_install = "cnc_manufacturing.setup.after_install"

# Document Events
doc_events = {
	"Job Card": {
		"before_save": "cnc_manufacturing.custom_fields.job_card.calculate_cycle_efficiency",
		"on_submit": "cnc_manufacturing.custom_fields.job_card.log_machine_hours"
	}
}

# Scheduled Tasks
scheduler_events = {
	"daily": [
		"cnc_manufacturing.report.itc_04_job_work_reconciliation.itc_04_job_work_reconciliation.check_overdue_subcontracting_items"
	]
}

# Fixtures for Exporting Custom Fields
fixtures = [
	{"dt": "Custom Field", "filters": [["module", "=", "CNC Manufacturing"]]},
	{"dt": "Property Setter", "filters": [["module", "=", "CNC Manufacturing"]]}
]
