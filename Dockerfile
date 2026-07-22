ARG FRAPPE_VERSION=version-15
FROM frappe/erpnext:${FRAPPE_VERSION}

# Copy the custom app
COPY --chown=frappe:frappe ./evmp /home/frappe/frappe-bench/apps/evmp

# Install the custom app in the bench virtual environment
# We use PIP to install the app inside the venv so Frappe can detect it
RUN /home/frappe/frappe-bench/env/bin/pip install -e /home/frappe/frappe-bench/apps/evmp
