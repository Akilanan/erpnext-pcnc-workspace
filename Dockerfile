FROM ghcr.io/frappe/erpnext:v15.20.0

USER frappe
WORKDIR /home/frappe/frappe-bench

EXPOSE 8000
CMD ["bench", "serve", "--port", "8000", "--host", "0.0.0.0"]
