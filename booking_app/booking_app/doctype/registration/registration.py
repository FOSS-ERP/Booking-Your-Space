# Copyright (c) 2025, FOSS ERP and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Registration(Document):

	def validate(self):
		self.set_full_name()

	def set_full_name(self):
		if self.first_name and self.last_name:
			self.full_name = f"{self.first_name} {self.last_name}".strip()

	def after_insert(self):
		# Mandatory checks
		if not (self.first_name and self.last_name and self.email_id and self.phone_no):
			return

		# -----------------------------
		# 1️⃣ Create User (if not exists)
		# -----------------------------
		if not frappe.db.exists("User", self.email_id):
			user = frappe.get_doc({
				"doctype": "User",
				"email": self.email_id,
				"first_name": self.first_name,
				"last_name": self.last_name,
				"phone": self.phone_no,
				"send_welcome_email": 0
			})
			user.flags.ignore_permissions = True
			user.insert()
		else:
			user = frappe.get_doc("User", self.email_id)

		# -----------------------------
		# 2️⃣ Create Customer
		# -----------------------------
		customer_name = self.company_name or self.full_name

		customer_doc = {
			"doctype": "Customer",
			"customer_name": customer_name,
			"tax_id": self.gstin or ""
		}

		customer = frappe.get_doc(customer_doc)
		customer.flags.ignore_permissions = True
		customer.insert()

		# -----------------------------
		# 3️⃣ Create / Update Contact
		# -----------------------------
		contact_name = frappe.db.exists("Contact", {"user": user.name})

		if contact_name:
			contact = frappe.get_doc("Contact", contact_name)
		else:
			contact = frappe.get_doc({
				"doctype": "Contact",
				"first_name": self.first_name,
				"last_name": self.last_name,
				"email_ids": [{
					"email_id": self.email_id,
					"is_primary": 1
				}],
				"phone_nos": [{
					"phone": self.phone_no,
					"is_primary_phone": 1
				}],
				"user": user.name
			})

		contact.append("links", {
			"link_doctype": "Customer",
			"link_name": customer.name
		})

		contact.flags.ignore_permissions = True
		contact.save()
