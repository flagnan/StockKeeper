from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import ObjectProperty
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from models import Item
from storage import Storage


class StockKeeperWidget(BoxLayout):
    name_input = ObjectProperty(None)
    qty_input = ObjectProperty(None)
    price_input = ObjectProperty(None)
    search_input = ObjectProperty(None)
    rv = ObjectProperty(None)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.storage = Storage()
        self.items = self.storage.load_data()
        self.update_rv()

    def update_rv(self, search_text=""):  # Обновляет список в RecycleView
        search_text = search_text.lower()
        filtered = [
            {
                'item_id': it.item_id,
                'item_name': it.name,
                'item_qty': str(it.quantity),
                'item_price': f"{it.price:.2f}"
            }
            for it in self.items if search_text in it.name.lower()
        ]
        self.rv.data = filtered

    def add_item(self):  # Добавляет новый товар и сохраняет в JSON
        name = self.name_input.text.strip()
        qty = self.qty_input.text.strip()
        price = self.price_input.text.strip()

        if not name or not qty or not price:
            self.show_error("Пожалуйста, заполните все поля")
            return

        try:
            qty_int = int(qty)
            price_float = float(price)
            if qty_int <= 0 or price_float <= 0:
                self.show_error("Значения должны быть больше 0")
                return
        except ValueError:
            self.show_error("Ошибка типов данных")
            return

        new_item = Item(name=name, quantity=qty_int, price=price_float)
        self.items.insert(0, new_item)
        self.storage.save_data(self.items)

        self.name_input.text = ""
        self.qty_input.text = ""
        self.price_input.text = ""
        self.update_rv(self.search_input.text)

    def delete_item(self, item_id):  # Удаляет товар по его ID
        self.items = [it for it in self.items if it.item_id != item_id]
        self.storage.save_data(self.items)
        self.update_rv(self.search_input.text)

    def filter_items(self, text):  # Фильтрует список по названию
        self.update_rv(text)

    def show_error(self, message):  # Отображает окно с ошибкой
        popup = Popup(
            title='Ошибка валидации',
            content=Label(text=message),
            size_hint=(None, None), size=(400, 200)
        )
        popup.open()


class StockKeeperApp(App):
    def build(self):
        self.title = 'StockKeeper'
        return StockKeeperWidget()


if __name__ == '__main__':
    StockKeeperApp().run()
