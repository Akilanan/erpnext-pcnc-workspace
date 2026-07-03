#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
cd ~/frappe-bench
echo "Creating site pcnc.local and installing database tables..."
bench new-site pcnc.local --force --admin-password admin --db-root-password admin
echo "Installing ERPNext onto pcnc.local..."
bench --site pcnc.local install-app erpnext
echo "Setting default site..."
bench use pcnc.local
