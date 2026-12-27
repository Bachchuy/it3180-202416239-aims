def search_by_category(cart, category):
    cat = category.strip().lower()
    return [item for item in cart.items if item.category and cat in item.category.lower()]


def search_by_title(cart, keyword):
    kw = keyword.strip().lower()
    return [item for item in cart.items if kw in item.title.lower()]
