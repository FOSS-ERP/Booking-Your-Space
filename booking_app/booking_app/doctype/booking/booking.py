# Copyright (c) 2025, FOSS ERP and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Booking(Document):
	pass

@frappe.whitelist()
def get_all_seats():
	return frappe.db.get_list("Seats", order_by = "creation", pluck="name")

@frappe.whitelist()
def get_meeting_rooms():
	return frappe.db.get_all("Meeting Room", fields=["room_name", "capacity", "location", "rate_per_hour", "image", "description"])