# Copyright (c) 2025, FOSS ERP and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class BookingPlan(Document):
	pass


@frappe.whitelist()
def get_booking_plan():
	data = frappe.db.get_all('Booking Plan', filters={
					'status': "Active"
				},
				fields = ["*"]
				)
	return data

@frappe.whitelist()
def get_booking_plan(category):
	item_group = ''
	if category == "dedicated_office":
		item_group = "Private Office Room"
	data = frappe.db.get_all(
		"Booking Plan",
		filters = {
			"plan_type" : item_group,
			"status" :  "Active"
		},
		fields = ["*"]
	)

	return data

