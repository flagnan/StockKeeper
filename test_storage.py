import unittest
import os
from models import Item
from storage import Storage


class TestStorage(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_data.json"
        self.storage = Storage(self.test_file)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_save_and_load(self):
        item = Item("Проверка модуля", 15, 250.0)
        self.storage.save_data([item])

        loaded_items = self.storage.load_data()
        self.assertEqual(len(loaded_items), 1)
        self.assertEqual(loaded_items[0].name, "Проверка модуля")
        self.assertEqual(loaded_items[0].quantity, 15)


if __name__ == '__main__':
    unittest.main()
