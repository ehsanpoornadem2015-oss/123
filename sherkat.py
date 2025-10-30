from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window

Window.clearcolor = (1, 1, 1, 1)

def calculate_arrangement(total_cartons, vehicle_type):
    if vehicle_type == "Truck":
        min_capacity, max_capacity = 25, 35
        max_rows = 14
    else:
        min_capacity, max_capacity = 32, 40
        max_rows = None

    capacities = range(max_capacity, min_capacity - 1, -1)
    all_options = []

    for capacity in capacities:
        num_rows = total_cartons // capacity
        remainder = total_cartons - (num_rows * capacity)
        if vehicle_type == "Truck" and num_rows > max_rows:
            continue
        all_options.append((num_rows, capacity, remainder))

    if not all_options:
        return [("No valid arrangement", False)]

    best_diff = min([abs(r) for _,_,r in all_options])
    sorted_options = sorted(all_options, key=lambda x: abs(x[2]))

    options_text = []
    for num_rows, cap, diff in sorted_options:
        star = "⭐" if abs(diff) == best_diff else ""
        sign = "+" if diff > 0 else "-"
        options_text.append((f"{num_rows} × {cap} {sign} {abs(diff)} {star}", star != ""))

    return options_text

class PackingLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=2, spacing=2, **kwargs)

        # دکمه‌های انتخاب Vehicle در بالاترین نقطه (کوچکتر شده)
        self.vehicle_type = "Truck"
        self.vehicle_layout = GridLayout(cols=2, spacing=4, size_hint=(1, 0.06))
        self.truck_btn = Button(text="Truck", font_size=48, size_hint=(1,1), background_color=(0,0.5,1,1))
        self.trailer_btn = Button(text="Trailer", font_size=48, size_hint=(1,1), background_color=(0.7,0.7,0.7,1))
        self.truck_btn.bind(on_press=self.select_truck)
        self.trailer_btn.bind(on_press=self.select_trailer)
        self.vehicle_layout.add_widget(self.truck_btn)
        self.vehicle_layout.add_widget(self.trailer_btn)
        self.add_widget(self.vehicle_layout)

        # متن "Total Cartons"
        self.add_widget(Label(text="Total Cartons:", font_size=42, size_hint=(1, 0.02), color=(0,0,0,1)))

        # قسمت وارد کردن عدد بزرگ
        self.carton_input = TextInput(
            multiline=False,
            input_filter="int",
            size_hint=(1, 0.01),
            font_size=100
        )
        self.carton_input.bind(text=self.auto_calculate)  # محاسبه خودکار هنگام تایپ
        self.add_widget(self.carton_input)

        # Caption گزینه‌های پیشنهادی
        self.suggestion_caption = Label(text="All Suggested Arrangements:", font_size=50, size_hint=(1,0.08))
        self.add_widget(self.suggestion_caption)

        # نمایش همه گزینه‌ها بدون ScrollView
        self.suggestion_layout = BoxLayout(orientation="vertical", size_hint_y=None, spacing=6)
        self.add_widget(self.suggestion_layout)

    # انتخاب Vehicle
    def select_truck(self, instance):
        self.vehicle_type = "Truck"
        self.truck_btn.background_color = (0,0.5,1,1)
        self.trailer_btn.background_color = (0.7,0.7,0.7,1)
        self.auto_calculate(None)

    def select_trailer(self, instance):
        self.vehicle_type = "Trailer"
        self.truck_btn.background_color = (0.7,0.7,0.7,1)
        self.trailer_btn.background_color = (0,0.5,1,1)
        self.auto_calculate(None)

    # محاسبه خودکار هنگام تغییر متن یا انتخاب وسیله
    def auto_calculate(self, instance, value=None):
        try:
            total_cartons = int(self.carton_input.text)
            self.update_suggestions(total_cartons)
        except ValueError:
            self.suggestion_layout.clear_widgets()
            self.suggestion_caption.text = "All Suggested Arrangements:"

    # به‌روزرسانی نتایج پیشنهادی
    def update_suggestions(self, total_cartons):
        options_text = calculate_arrangement(total_cartons, self.vehicle_type)
        self.suggestion_caption.text = f"All Suggested Arrangements ({self.vehicle_type}):"
        self.suggestion_layout.clear_widgets()
        for opt_text, is_best in options_text:
            lbl = Label(text=opt_text, size_hint_y=None, height=110)
            lbl.font_size = 50 if is_best else 46
            lbl.color = (0,0,0,1) if is_best else (1,0,0,1)
            self.suggestion_layout.add_widget(lbl)

class PackingApp(App):
    def build(self):
        return PackingLayout()

if __name__ == "__main__":
    PackingApp().run()