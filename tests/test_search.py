import unittest
from aims.cart import Cart
from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category, search_by_title


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.cart = Cart()
        self.cart.add_dvd(DigitalVideoDisc("The Lion King", "Animation", cost=19.95))
        self.cart.add_dvd(DigitalVideoDisc("Star Wars", "Science Fiction", cost=24.95))

    def test_search_by_title_case_insensitive(self):
        res = search_by_title(self.cart, "lion")
        self.assertEqual([d.title for d in res], ["The Lion King"])

    def test_search_by_category(self):
        res = search_by_category(self.cart, "animation")
        self.assertEqual([d.title for d in res], ["The Lion King"])


if __name__ == "__main__":
    unittest.main()
