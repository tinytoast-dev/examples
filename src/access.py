def can_view_document(viewer: dict, doc: dict) -> bool:
    if viewer["tenant_id"] != doc["tenant_id"]:
        return False
    return viewer["role"] == "admin" or viewer["role"] == "member"
