import wx


class SplashScreen(wx.Frame):

    def __init__(self, ventana_principal):
        super().__init__(
            None,
            title="OrdMind - Cargando..."
        )

        self.ventana_principal = ventana_principal

        panel = wx.Panel(self)

        imagen = wx.Image(
            "/home/babycake/Downloads/poo 2026/estructura de datos/app poo/splash ordmind.png"
        )

        imagen = imagen.Scale(
            450,
            450,
            wx.IMAGE_QUALITY_HIGH
        )

        bitmap = wx.Bitmap(imagen)

        wx.StaticBitmap(
            panel,
            bitmap=bitmap
        )

        self.Centre()

        self.timer = wx.Timer(self)

        self.Bind(
            wx.EVT_TIMER,
            self.cerrar_splash,
            self.timer
        )

        self.timer.Start(4000)

    def cerrar_splash(self, event):

        self.timer.Stop()

        self.Destroy()

        ventana = self.ventana_principal()

        ventana.Show()