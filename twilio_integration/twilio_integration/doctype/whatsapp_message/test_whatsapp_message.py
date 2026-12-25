# Copyright (c) 2021, Frappe and Contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase

from twilio_integration.twilio_integration.doctype.whatsapp_message.whatsapp_message import is_blocked


class TestWhatsAppMessage(FrappeTestCase):
	def test_is_blocked(self):
		message = frappe.new_doc("WhatsApp Message")
		message.to = "whatsapp:+971501110001"
		self.assertFalse(is_blocked(message))

		frappe.get_doc({"doctype": "Blocked Phone Number", "phone_no": "+971501110001"}).insert()
		self.assertTrue(is_blocked(message))
