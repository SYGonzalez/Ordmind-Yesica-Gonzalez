import wx
from wx.lib.checkbox import GenCheckBox
from fecha import obtener_fecha


def _c(hex_color):
    return wx.Colour(hex_color)


def _estilo_boton(boton):
    boton.SetBackgroundColour(_c("#A66BE1"))
    if wx.Platform == "__WXMAC__":
        boton.SetForegroundColour(_c("#222222"))
    else:
        boton.SetForegroundColour(_c("#FFFFFF"))


def _estilo_tarea(checkbox):
    checkbox.SetBackgroundColour(_c("#FFFFFF"))
    checkbox.SetForegroundColour(_c("#222222"))
    fuente = wx.Font(
        14,
        wx.FONTFAMILY_DEFAULT,
        wx.FONTSTYLE_NORMAL,
        wx.FONTWEIGHT_NORMAL,
    )
    checkbox.SetFont(fuente)


class PaginaInicio(wx.Panel):

    def __init__(self, parent):
        super().__init__(parent)

        self.SetBackgroundColour(_c("#FFFFFF"))
        self.SetForegroundColour(_c("#222222"))

        self.tareas = []

        self.contador_tareas = None

        self.crear_interfaz()


        
    def crear_interfaz(self):

        sizer_principal = wx.BoxSizer(wx.VERTICAL)
        font_universal = wx.Font(17, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_ITALIC, wx.FONTWEIGHT_HEAVY)
        color_general = _c("#222222")
        # SUPERIOR

        fila_superior = wx.BoxSizer(wx.HORIZONTAL)

        saludo = wx.StaticText(self,label="Hola Usuario!")
        saludo.SetFont(font_universal)
        saludo.SetForegroundColour(color_general)


        self.contador_tareas = wx.StaticText(self,label="0 tareas pendientes")
        self.contador_tareas.SetFont(font_universal)
        self.contador_tareas.SetForegroundColour(color_general)

        fecha = wx.StaticText(self,label=obtener_fecha())
        fecha.SetFont(font_universal)
        fecha.SetForegroundColour(color_general)

        fila_superior.Add(saludo,0,wx.ALL,20)
        fila_superior.AddStretchSpacer()
        fila_superior.Add(self.contador_tareas,0,wx.ALL,20)
        fila_superior.AddStretchSpacer()
        fila_superior.Add(fecha,0,wx.ALL,20)

        
        # CENTRO

        fila_central = wx.BoxSizer(wx.HORIZONTAL)
        
        self.lista_tareas = wx.BoxSizer(wx.VERTICAL)

        box_tareas = wx.StaticBox(self,label="Tareas de Hoy")
        box_tareas.SetFont(font_universal)
        box_tareas.SetForegroundColour(color_general)
        tareas_sizer = wx.StaticBoxSizer(box_tareas,wx.VERTICAL)

        tareas_sizer.Add(self.lista_tareas,1,wx.EXPAND | wx.ALL,10)
        fila_central.Add(tareas_sizer,1,wx.ALL | wx.EXPAND,15)


        # BOTONES
        fila_botones = wx.BoxSizer(wx.HORIZONTAL)

        btn_agregar = wx.Button(self, label="Agregar tarea")
        btn_eliminar = wx.Button(self, label="Eliminar tarea")
        _estilo_boton(btn_agregar)
        _estilo_boton(btn_eliminar)

        btn_agregar.Bind(wx.EVT_BUTTON,self.agregar_tarea)

        btn_eliminar.Bind(wx.EVT_BUTTON,self.eliminar_tarea)
        
        fila_botones.Add(btn_agregar,15,wx.ALL,20)

        fila_botones.Add(btn_eliminar,15,wx.ALL,20)
        
        # =====================================

        sizer_principal.Add(
            fila_superior,
            0,
            wx.EXPAND
        )

        sizer_principal.Add(
            fila_central,
            1,
            wx.EXPAND
        )

        sizer_principal.Add(
            fila_botones,
            0,
            wx.CENTER
        )

        self.SetSizer(sizer_principal)

    def agregar_tarea(self, event):

            dialogo = wx.TextEntryDialog(
                self,
                "Escribí la tarea:",
                "Nueva tarea"
             )

            if dialogo.ShowModal() == wx.ID_OK:

                texto = dialogo.GetValue()

                if texto.strip():

                    checkbox = GenCheckBox(self, label=texto)
                    _estilo_tarea(checkbox)
                    checkbox.Bind(
                        wx.EVT_CHECKBOX,
                        self.cambiar_estado_tarea
                    )

                    self.tareas.append(checkbox)
                    self.lista_tareas.Add(
                        checkbox,
                        0,
                        wx.ALL,
                        5
                    )
                    self.Layout()
                    self.actualizar_contador()

            dialogo.Destroy()



    def cambiar_estado_tarea(self, event):
        checkbox = event.GetEventObject()

        if checkbox.GetValue():
            checkbox.SetForegroundColour(_c("#2E7D32"))
        else:
            checkbox.SetForegroundColour(_c("#222222"))

        checkbox.Refresh()
        self.actualizar_contador()

    def eliminar_tarea(self, event):

                for tarea in self.tareas:

                    if tarea.GetValue():

                      tarea.Destroy()
                      self.tareas.remove(tarea)
                      break

                self.Layout()
                self.actualizar_contador()
    def actualizar_contador(self):

        pendientes = 0

        for tarea in self.tareas:

         if not tarea.GetValue():
            pendientes += 1

        self.contador_tareas.SetLabel(
            f"{pendientes} tareas pendientes"
        )

        self.Layout()