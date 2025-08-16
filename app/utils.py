from app.models import Item




def find_matches(item):
    """Simple matching: same city + opposite category + keyword in title"""
    keyword = item.title.lower()
    opposite_category = "found" if item.category == "lost" else "lost"

    matches = Item.query.filter(
        Item.city == item.city,
        Item.category == opposite_category,
        Item.title.ilike(f"%{keyword}%")
    ).all()
    return matches

    