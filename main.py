
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle
from kivy.clock import Clock
from datetime import datetime

Window.clearcolor = (0.025, 0.03, 0.05, 1)

class GlassButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_color = (0, 0, 0, 0)
        with self.canvas.before:
            Color(0.12, 0.15, 0.20, 0.85)
            self.bg = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[22]
            )
        self.bind(pos=self.update_bg, size=self.update_bg)

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

class CrossXLauncher(App):

    def build(self):
        self.root_layout = BoxLayout(
            orientation="vertical",
            padding=24,
            spacing=18
        )

        # Dynamic Island
        self.island = Label(
            text="[b]X  •  CROSSX[/b]",
            markup=True,
            size_hint=(1, 0.10),
            font_size="16sp"
        )
        self.root_layout.add_widget(self.island)

        # Branding
        self.brand = Label(
            text="[b]CROSSX[/b]",
            markup=True,
            font_size="22sp",
            size_hint=(1, 0.10),
            color=(0.75, 0.85, 1, 1)
        )
        self.root_layout.add_widget(self.brand)

        # Clock
        self.clock = Label(
            text="00:00",
            font_size="68sp",
            size_hint=(1, 0.20)
        )
        self.root_layout.add_widget(self.clock)

        self.date = Label(
            text="Loading date...",
            font_size="16sp",
            color=(0.7, 0.75, 0.82, 1)
        )
        self.root_layout.add_widget(self.date)

        Clock.schedule_interval(self.update_clock, 1)
        self.update_clock(0)

        self.root_layout.add_widget(Widget())

        # Quick controls
        controls = BoxLayout(
            size_hint=(1, 0.14),
            spacing=10
        )

        for name in ["Torch", "Hotspot", "DND"]:
            btn = GlassButton(
                text=name,
                font_size="14sp"
            )
            btn.bind(on_release=self.control_message)
            controls.add_widget(btn)

        self.root_layout.add_widget(controls)

        # App drawer
        drawer = GlassButton(
            text="OPEN APP DRAWER",
            size_hint=(1, 0.12),
            font_size="16sp"
        )
        drawer.bind(on_release=self.open_drawer)
        self.root_layout.add_widget(drawer)

        return self.root_layout

    def update_clock(self, dt):
        now = datetime.now()
        self.clock.text = now.strftime("%I:%M")
        self.date.text = now.strftime("%A, %d %B")

    def control_message(self, instance):
        self.island.text = f"[b]{instance.text}[/b]"

    def open_drawer(self, instance):
        self.island.text = "[b]APP DRAWER COMING[/b]"

if __name__ == "__main__":
    CrossXLauncher().run()
