STATUS_MAP = {
    "draft": "draft",
    "live": "published",
    "approved": "published",
}


def map_status(review_state):
    return STATUS_MAP.get(review_state, "unknown")
