import frappe
from frappe.model.document import Document

_original_save = Document.save

def patched_save(self, *args, **kwargs):
    """Log every save in the system."""
    frappe.logger().info(f"[MonkeyPatch] {self.doctype} '{self.name}' was saved.")

    return _original_save(self, *args, **kwargs)


Document.save = patched_save
