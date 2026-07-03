# CNC Manufacturing (ERPNext Customization for PCNC)

An ERPNext custom application tailored specifically for **Precision CNC Machining & Manufacturing Companies (PCNC)**. This app implements comprehensive solutions for high-precision manufacturing, end-to-end quality assurance, shop floor IoT integration, and Indian statutory compliance.

## Key Features & Operational Benefits

### 1. Manufacturing & Shop Floor
- **Hierarchical BOM & Routing**: Maps complex raw materials, specialized alloy rods/billets, and multi-stage CNC sequential machining operations (Turning, Milling, Drilling, Grinding).
- **Material Requirements Planning (MRP)**: Forecasts alloy and tool requirements based on production demand and automated reorder points.
- **Enhanced Job Cards & Work Orders**: Real-time digital interfaces for operator check-in/out, cycle time logging, scrap recording, and CNC program tracking.
- **Stock Reservation**: Digitally locks specific heat-treated batches and raw stock for active Work Orders.

### 2. Subcontracting & Job Work
- **Outbound & Inward Subcontracting**: Tracks raw materials sent out for plating/anodizing/heat treatment or proprietary castings received from customers (Customer Provided Stock).
- **Landed Cost Vouchers**: Accurately allocates freight, customs duties, and handling costs directly into finished component inventory valuation.

### 3. Quality Management (QMS)
- **Multi-Stage Inspections**: Mandatory incoming raw material checks (IQC), in-process machining dimensional checks (IPQC), and pre-dispatch final inspections (FQC).
- **CAPA & Non-Conformance Reports (NCR)**: Automated corrective and preventive actions for out-of-tolerance components, linked directly to scrap and rework workflows.
- **Statistical Process Control (SPC)**: Supports X-bar and R chart telemetry logging.

### 4. Inventory & Traceability
- **Serial & Batch Genealogy**: Full forward and backward end-to-end traceability from raw material heat/cast number to finished aerospace/automotive component serial numbers.
- **Automated Replenishment**: Barcode scanning support and automated ROP alerts.

### 5. Plant Maintenance & IoT Integration
- **Preventive Maintenance (CMMS)**: Schedules CNC machine servicing based on running spindle hours.
- **IoT & SCADA Integration**: Direct REST API ingestion endpoints (`cnc_manufacturing.api.iot_telemetry`) for MTConnect/OPC-UA machine controllers to monitor spindle RPM, temperature, and machine status.

### 6. Indian Localization
- **Native GST & E-Invoicing**: Full integration with Frappe India Compliance for IRN generation, QR codes, and E-Way bills.
- **Statutory Reporting (ITC-04, TDS, TCS)**: Automated Form ITC-04 reporting for tracking goods dispatched to job workers and received back within statutory timeframes.

### 7. HR & Payroll
- **Biometric Attendance Sync**: Automated shift attendance integration.
- **Indian Statutory Payroll**: Native handling of EPF, ESI, Professional Tax, and TDS.

## License
MIT
