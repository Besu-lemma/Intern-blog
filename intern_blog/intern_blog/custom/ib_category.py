import frappe

def validate_category(doc, method):
    if not doc.name:
        frappe.throw("Category name is required.")

@frappe.whitelist()
def get_categories():
    return frappe.get_all(
        "IB Category",
        fields=["name", "title", "description", "created_at"],
        order_by="creation desc"
    )

@frappe.whitelist()
def create_category(title, description=None):
  
    cat = frappe.get_doc({
        "doctype": "IB Category",
        "title": title,
        "description": description,
    })

    cat.insert(ignore_permissions=True)
    frappe.db.commit()

    return {"message": "Category created", "category": cat.name}
