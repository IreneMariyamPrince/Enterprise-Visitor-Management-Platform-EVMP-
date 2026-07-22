# Copyright (c) 2026, Irene and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class EVMPVisitRequest(Document):
	def validate(self):
		if self.start_datetime and self.end_datetime:
			if self.start_datetime >= self.end_datetime:
				frappe.throw("End Datetime must be after Start Datetime")
