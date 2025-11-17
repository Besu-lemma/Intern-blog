import frappe
from frappe.model.document import Document

class IBPost(Document):
    def validate(self):
        if self.status == "Published" and not self.publish_date:
            frappe.throw("Publish Date is required for Published posts")
        if self.publish_date and self.publish_date < frappe.utils.nowdate():
            frappe.throw("Publish Date cannot be in the past")