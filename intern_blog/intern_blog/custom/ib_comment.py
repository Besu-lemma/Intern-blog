import frappe

def ib_comment_validate(doc, method):
    if not doc.post or not doc.content:
        frappe.throw("Post and content are required.")

@frappe.whitelist()
def get_comments(post_name):
   
    return frappe.get_all(
        "IB Comment",
        filters={"post": post_name},
        fields=["name", "post", "commenter", "content", "created_at"],
        order_by="creation desc"
    )

@frappe.whitelist()
def create_comment(post, content):

    comment = frappe.get_doc({
        "doctype": "IB Comment",
        "post": post,
        "commenter": frappe.session.user, 
        "content": content,
    })

    comment.insert(ignore_permissions=True)
    frappe.db.commit()

    return {"message": "Comment added", "comment_id": comment.name}
