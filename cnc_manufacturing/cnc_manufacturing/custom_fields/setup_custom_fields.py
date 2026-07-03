import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields as _create_custom_fields

def create_custom_fields():
	custom_fields = {
		"Job Card": [
			{
				"fieldname": "cnc_section",
				"fieldtype": "Section Break",
				"label": "CNC Machining & Operator Data",
				"insert_after": "workstation"
			},
			{
				"fieldname": "cnc_program_number",
				"fieldtype": "Data",
				"label": "G-Code / CNC Program #",
				"insert_after": "cnc_section"
			},
			{
				"fieldname": "scrap_weight_kg",
				"fieldtype": "Float",
				"label": "Scrap Weight (kg)",
				"insert_after": "cnc_program_number"
			},
			{
				"fieldname": "cycle_efficiency",
				"fieldtype": "Percent",
				"label": "Cycle Efficiency (%)",
				"read_only": 1,
				"insert_after": "scrap_weight_kg"
			}
		],
		"Work Order": [
			{
				"fieldname": "material_alloy_grade",
				"fieldtype": "Data",
				"label": "Alloy Specification / Grade",
				"insert_after": "production_item"
			},
			{
				"fieldname": "heat_number",
				"fieldtype": "Data",
				"label": "Raw Material Heat / Cast #",
				"insert_after": "material_alloy_grade"
			}
		],
		"Quality Inspection": [
			{
				"fieldname": "inspection_stage",
				"fieldtype": "Select",
				"label": "CNC Stage",
				"options": "Incoming (IQC)\nIn-Process (IPQC)\nFinal (FQC)",
				"insert_after": "inspection_type"
			}
		]
	}
	_create_custom_fields(custom_fields)
