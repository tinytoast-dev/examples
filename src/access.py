def can_view_document(viewer: dict, doc: dict) -> bool:
    return viewer["role"] == "admin" or viewer["role"] == "member"
