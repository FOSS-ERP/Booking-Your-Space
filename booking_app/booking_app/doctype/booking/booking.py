# Copyright (c) 2025, FOSS ERP and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Booking(Document):
	pass

@frappe.whitelist()
def get_all_seats():
	return frappe.db.get_list("Seats", pluck="name")