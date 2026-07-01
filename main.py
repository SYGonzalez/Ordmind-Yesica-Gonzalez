import wx
import wx.lib.agw.labelbook as LB
import aboutbox
from pagina_inicio import PaginaInicio
from pagina_configuracion import PaginaConfiguracion

from splash import SplashScreen

class VentanaPrincipal(wx.Frame):

    def __init__(self):
        super().__init__(None,title="OrdMind 🧠",size=(900, 700))

        self.SetBackgroundColour(wx.WHITE)

        self.crear_interfaz()

        self.Centre()


    # INTERFAZ PRINCIPAL
    

    def crear_interfaz(self):

        panel = wx.Panel(self)

        estilos = (
            LB.INB_LEFT |
            LB.INB_DRAW_SHADOW |
            LB.INB_FIT_LABELTEXT |
            LB.INB_GRADIENT_BACKGROUND)

        self.menu = LB.LabelBook(panel,agwStyle=estilos)

        self.menu.SetColour(
            LB.INB_TAB_AREA_BACKGROUND_COLOUR,
            wx.Colour("#C084FC"))

        self.menu.SetColour(
            LB.INB_ACTIVE_TAB_COLOUR,
            wx.WHITE)

        self.menu.SetColour(
            LB.INB_TEXT_COLOUR,
            wx.WHITE)

        self.menu.SetColour(
            LB.INB_ACTIVE_TEXT_COLOUR,
            wx.BLACK)

        self.menu.SetColour(
            LB.INB_HILITE_TAB_COLOUR,
            wx.Colour("#9F4CF1"))
        
        self.menu.AddPage(
            PaginaInicio(self.menu),
            "🏠Inicio")
    

        self.menu.AddPage(
            PaginaConfiguracion(self.menu, self.abrir_about),
            "⚙️ Configuración")

        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(self.menu, 1, wx.EXPAND)

        panel.SetSizer(sizer)

    # ==================================================

    def abrir_about(self, event):
        panel = aboutbox.TestPanel(self, None)
        panel.OnButton(None)
        panel.Destroy()


if __name__ == "__main__":
    app = wx.App()
    splash = SplashScreen(VentanaPrincipal)
    splash.Show()
    app.MainLoop()