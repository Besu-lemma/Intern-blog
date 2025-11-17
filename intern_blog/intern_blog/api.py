import frappe

def _user_has_role(*roles):
    "role check"
    user = frappe.session.user if hasattr(frappe, "session") else None
    user_roles = set(frappe.get_roles(user))
    return bool(user_roles.intersection(set(roles)))

def ib_post_validate(doc, method):

    if not doc.title or not doc.content:
        frappe.throw("Title and content are required.")

    if doc.status == "Published":
        if not _user_has_role("Editor", "Admin"):
            frappe.throw("You do not have permission to publish posts.")

def ib_post_on_update(doc, method):
    if doc.status == "Published" and not doc.publish_date:
        doc.publish_date = frappe.utils.now()
        frappe.db.set_value("IB Post", doc.name, "publish_date", doc.publish_date)

    try:
        frappe.logger().info(f"IB Post '{doc.title}' was updated by {frappe.session.user}")
    except Exception:
        pass

@frappe.whitelist()
def bulk_publish(post_names):
   
    post_names = frappe.parse_json(post_names)

    if not _user_has_role("Editor", "Admin"):
        frappe.throw("Permission denied. Only Editors or Admins can publish posts.")

    updated_posts = []

    for name in post_names:
        post = frappe.get_doc("IB Post", name)

       
        if post.status != "Published":
            post.status = "Published"
            post.save()
            updated_posts.append(name)

    frappe.db.commit()

    return {
        "message": "The selected posts are published successfully.",
        "updated": updated_posts,
        "count": len(updated_posts)
    }

@frappe.whitelist()
def get_post_summary():
    """summary of posts for dashboard"""

    total_posts = frappe.db.count("IB Post")
    draft_count = frappe.db.count("IB Post", filters={"status": "Draft"})
    published_count = frappe.db.count("IB Post", filters={"status": "Published"})

    recent_posts = frappe.get_all(
        "IB Post",
        fields=["name", "title", "author", "publish_date", "status"],
        filters={"status": "Published"},
        order_by="publish_date desc",
        limit=5
    )

    return {
        "total_posts": total_posts,
        "draft_count": draft_count,
        "published_count": published_count,
        "recent_posts": recent_posts
    }
