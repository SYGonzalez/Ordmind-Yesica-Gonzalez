import wx


def _c(hex_color):
    return wx.Colour(hex_color)


def _estilo_boton(boton):
    boton.SetBackgroundColour(_c("#A66BE1"))
    if wx.Platform == "__WXMAC__":
        boton.SetForegroundColour(_c("#222222"))
    else:
        boton.SetForegroundColour(_c("#FFFFFF"))


class PaginaConfiguracion(wx.Panel):

    def __init__(self, parent, abrir_about):
        super().__init__(parent)

        self.SetBackgroundColour(_c("#FFFFFF"))
        self.SetForegroundColour(_c("#222222"))

        sizer = wx.BoxSizer(wx.VERTICAL)

        titulo = wx.StaticText(self, label="Configuración")
        titulo.SetForegroundColour(_c("#222222"))

        fuente = titulo.GetFont()
        fuente.SetPointSize(18)
        fuente.SetWeight(wx.FONTWEIGHT_BOLD)
        titulo.SetFont(fuente)

        btn_about = wx.Button(self, label="Acerca de OrdMind")
        _estilo_boton(btn_about)
        btn_about.Bind(wx.EVT_BUTTON, abrir_about)

        sizer.Add(titulo, 0, wx.ALL, 20)
        sizer.Add(btn_about, 0, wx.ALL, 20)

        self.SetSizer(sizer)
