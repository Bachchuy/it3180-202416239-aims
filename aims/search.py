def search_by_title(cart, keyword):
    kw = keyword.strip().lower()
    return [item for item in cart.items if kw in item.title.lower()]
