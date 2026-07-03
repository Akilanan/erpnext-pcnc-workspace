import sys
import types
import json
from pathlib import Path

# Provide mock frappe module if running outside Frappe Bench virtualenv
try:
	import frappe
except ModuleNotFoundError:
	mock_frappe = types.ModuleType("frappe")
	mock_frappe._ = lambda x: x
	mock_frappe.logger = lambda: types.SimpleNamespace(info=lambda x: None)
	
	mock_utils = types.ModuleType("frappe.utils")
	mock_utils.flt = lambda x, precision=None: round(float(x), precision) if (precision is not None and x) else (float(x) if x else 0.0)
	mock_utils.add_days = lambda d, days: "2027-07-01"
	mock_utils.getdate = lambda d: d
	mock_utils.nowdate = lambda: "2026-07-01"
	
	mock_frappe.utils = mock_utils
	sys.modules["frappe"] = mock_frappe
	sys.modules["frappe.utils"] = mock_utils

print("="*60)
print("Running CNC Manufacturing ERPNext Custom App Verification")
print("="*60)

# 1. Verify Hooks
try:
	from cnc_manufacturing import hooks
	print(f"[SUCCESS] Loaded Hooks: App '{hooks.app_title}'")
	print(f"          Publisher: {hooks.app_publisher}")
	print(f"          Registered Job Card Events: {list(hooks.doc_events.get('Job Card', {}).keys())}")
	print(f"          Registered Schedulers: {list(hooks.scheduler_events.keys())}")
except Exception as e:
	print(f"[ERROR] Failed to load hooks: {e}")
	sys.exit(1)

# 2. Verify Cycle Efficiency Calculation Logic
try:
	from cnc_manufacturing.custom_fields.job_card import calculate_cycle_efficiency
	
	class MockJobCard:
		def __init__(self):
			self.total_completed_qty = 50
			self.time_in_mins = 4.0        # Expected 4.0 mins per piece = 200 mins total expected
			self.total_time_in_mins = 210  # Actual took 210 mins
			self.cycle_efficiency = 0.0

	mock_jc = MockJobCard()
	calculate_cycle_efficiency(mock_jc, None)
	print(f"[SUCCESS] Job Card Efficiency Calculation Test:")
	print(f"          Expected Time: 200 mins | Actual Time: 210 mins")
	print(f"          Calculated Cycle Efficiency: {mock_jc.cycle_efficiency}%")
	assert mock_jc.cycle_efficiency == 95.24, f"Expected 95.24%, got {mock_jc.cycle_efficiency}%"
except Exception as e:
	print(f"[ERROR] Failed cycle efficiency test: {e}")
	sys.exit(1)

# 3. Verify DocType JSON definitions
doctypes = [
	("CNC Machine Telemetry", "cnc_machine_telemetry"),
	("Non Conformance Report", "non_conformance_report"),
	("CAPA Action", "capa_action")
]
for dt_label, dt_folder in doctypes:
	json_path = Path(__file__).parent / "cnc_manufacturing" / "doctype" / dt_folder / f"{dt_folder}.json"
	if json_path.exists():
		with open(json_path) as f:
			data = json.load(f)
		print(f"[SUCCESS] DocType JSON Verified: '{data.get('name')}' ({len(data.get('fields', []))} fields)")
	else:
		print(f"[ERROR] Missing JSON for {dt_label} at {json_path}")
		sys.exit(1)

# 4. Verify Report Columns & Execution
try:
	from cnc_manufacturing.report.itc_04_job_work_reconciliation.itc_04_job_work_reconciliation import get_columns
	cols = get_columns()
	print(f"[SUCCESS] Statutory Form ITC-04 Report Columns Loaded ({len(cols)} columns)")
except Exception as e:
	print(f"[ERROR] Failed to load report columns: {e}")
	sys.exit(1)

print("="*60)
print("ALL VERIFICATION TESTS PASSED SUCCESSFULLY!")
print("="*60)
