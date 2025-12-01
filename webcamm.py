from kivy.app import App
from kivy.uix.screenmanager import ScreenManager,Screen
from kivy.lang import Builder
import time
from fileshare import Fileshare
from kivy.core.clipboard import Clipboard

Builder.load_file('frontend.kv')
class RockWidget(ScreenManager):
    pass
class Screen_cam(Screen):
    def start_cam(self):
        self.ids.camera.play=True
        self.ids.button1.text="stop camera"
    def stop_cam(self):
        self.ids.camera.play=False
        self.ids.button1.text="start camera"
        self.ids.camera.texture=None
    def capture(self):
        current_time=time.strftime("%Y%m%d-%H%M%S")
        self.filename=(current_time+".png")
        self.ids.camera.export_to_png(self.filename)
        print(self.filename)
        self.manager.current = "image_screen"
        self.manager.current_screen.ids.img.source=self.filename
        self.manager.current = "image_screen"

class image_screen(Screen):
    def create(self):
       filename=App.get_running_app().root.ids.webcam.filename
       obj=Fileshare(filename)
       self.url1= obj.generate()
       self.ids.l1.text=self.url1
    def copy(self):
        try:
            Clipboard.copy(self.url1)
        except:
            self.ids.l1.text="create a link first"




class MyApp(App):
    def build(self):
        return RockWidget()
if __name__ == "__main__":
    MyApp().run()


