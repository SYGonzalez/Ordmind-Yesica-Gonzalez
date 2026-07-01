import wx


class PaginaConfiguracion(wx.Panel):

    def __init__(self, parent, abrir_about):
        super().__init__(parent)

        self.SetBackgroundColour(wx.WHITE)

        sizer = wx.BoxSizer(wx.VERTICAL)

        titulo = wx.StaticText(self,label="Configuración")

        fuente = titulo.GetFont()
        fuente.SetPointSize(18)
        fuente.SetWeight(wx.FONTWEIGHT_BOLD)
        titulo.SetFont(fuente)

        btn_about = wx.Button(self,label="Acerca de OrdMind")
        btn_about.Bind(wx.EVT_BUTTON,abrir_about)

        sizer.Add(titulo,0,wx.ALL,20)
        sizer.Add(btn_about,0,wx.ALL,20)

        self.SetSizer(sizer)