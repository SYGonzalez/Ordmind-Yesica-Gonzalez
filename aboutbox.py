#!/usr/bin/env python

import wx
import wx.adv
from wx.lib.wordwrap import wordwrap

#----------------------------------------------------------------------

DESCRIPTION = (
    "A \"Ord Mind\" es una aplicacion creada en codigo abierto "
    "\"con Wxphyton\" para la materia de programacion orinetada a objetos "
    "que busca ayudar con la organizacion de las tareas"
)

DEVELOPERS = [
    "alumna: Yesicas Soledad gonzalez",
    "Profesor: Javier castillo",
    "materia: programacion orientada a objetos",
]

licenseText = (
    "Este programa es software libre: puede redistribuirlo y/o modificarlo "
    "bajo los términos de la Licencia General Pública de GNU publicada por la "
    "Free Software Foundation, ya sea la versión 3 de la Licencia, o (a su "
    "elección) cualquier versión posterior.\n\n"
    "Este programa se distribuye con la esperanza de que sea útil pero SIN "
    "NINGUNA GARANTÍA; incluso sin la garantía implícita de MERCANTIBILIDAD o "
    "CALIFICADA PARA UN PROPÓSITO EN PARTICULAR. Vea la Licencia General "
    "Pública de GNU para más detalles."
)


def _c(hex_color):
    return wx.Colour(hex_color)


def _etiqueta(parent, texto, negrita=False, tamano=None):
    etiqueta = wx.StaticText(parent, label=texto)
    etiqueta.SetForegroundColour(_c("#222222"))
    etiqueta.SetBackgroundColour(_c("#FFFFFF"))
    fuente = etiqueta.GetFont()
    if negrita:
        fuente.SetWeight(wx.FONTWEIGHT_BOLD)
    if tamano:
        fuente.SetPointSize(tamano)
    etiqueta.SetFont(fuente)
    return etiqueta


def _estilo_boton(boton):
    boton.SetBackgroundColour(_c("#A66BE1"))
    if wx.Platform == "__WXMAC__":
        boton.SetForegroundColour(_c("#222222"))
    else:
        boton.SetForegroundColour(_c("#FFFFFF"))


def _seccion_colapsable(parent, titulo, texto, ancho=440):
    panel = wx.CollapsiblePane(
        parent,
        label=titulo,
        style=wx.CP_DEFAULT_STYLE | wx.CP_NO_TLW_RESIZE,
    )
    panel.Collapse()

    cuerpo = panel.GetPane()
    cuerpo.SetBackgroundColour(_c("#FFFFFF"))

    sizer_cuerpo = wx.BoxSizer(wx.VERTICAL)
    contenido = _etiqueta(cuerpo, wordwrap(texto, ancho, wx.ClientDC(cuerpo)))
    sizer_cuerpo.Add(contenido, 0, wx.ALL | wx.EXPAND, 8)
    cuerpo.SetSizer(sizer_cuerpo)

    return panel


class AboutDialog(wx.Dialog):

    def __init__(self, parent):
        super().__init__(
            parent,
            title="Acerca de OrdMind",
            size=(500, 480),
            style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER,
        )
        self.SetBackgroundColour(_c("#FFFFFF"))

        contenido = wx.ScrolledWindow(
            self,
            style=wx.VSCROLL | wx.HSCROLL,
        )
        contenido.SetBackgroundColour(_c("#FFFFFF"))
        contenido.SetForegroundColour(_c("#222222"))
        contenido.SetScrollRate(10, 10)

        sizer = wx.BoxSizer(wx.VERTICAL)

        sizer.Add(
            _etiqueta(contenido, "OrdMind", negrita=True, tamano=20),
            0,
            wx.ALL | wx.ALIGN_CENTER,
            12,
        )
        sizer.Add(
            _etiqueta(contenido, "Versión 1.0.0"),
            0,
            wx.LEFT | wx.RIGHT | wx.ALIGN_CENTER,
            8,
        )
        sizer.Add(
            _etiqueta(contenido, "(c) 2026 Yesica Soledad Gonzalez"),
            0,
            wx.ALL | wx.ALIGN_CENTER,
            8,
        )

        seccion_descripcion = _seccion_colapsable(
            contenido,
            "Descripción",
            DESCRIPTION,
        )
        sizer.Add(seccion_descripcion, 0, wx.ALL | wx.EXPAND, 8)

        creditos = "\n".join(DEVELOPERS)
        seccion_creditos = _seccion_colapsable(
            contenido,
            "Créditos",
            creditos,
        )
        sizer.Add(seccion_creditos, 0, wx.ALL | wx.EXPAND, 8)

        enlace = wx.adv.HyperlinkCtrl(
            contenido,
            label="https://github.com/SYGonzalez",
            url="https://github.com/SYGonzalez",
        )
        enlace.SetForegroundColour(_c("#6B21A8"))
        sizer.Add(enlace, 0, wx.ALL | wx.ALIGN_CENTER, 10)

        seccion_licencia = _seccion_colapsable(
            contenido,
            "Licencia",
            licenseText,
            ancho=460,
        )
        sizer.Add(seccion_licencia, 0, wx.ALL | wx.EXPAND, 8)

        contenido.SetSizer(sizer)
        self.contenido = contenido

        btn_cerrar = wx.Button(self, label="Cerrar")
        _estilo_boton(btn_cerrar)
        btn_cerrar.Bind(wx.EVT_BUTTON, lambda event: self.EndModal(wx.ID_OK))

        principal = wx.BoxSizer(wx.VERTICAL)
        principal.Add(contenido, 1, wx.EXPAND | wx.ALL, 10)
        principal.Add(btn_cerrar, 0, wx.ALL | wx.ALIGN_CENTER, 10)
        self.SetSizer(principal)

        for panel in (
            seccion_descripcion,
            seccion_creditos,
            seccion_licencia,
        ):
            panel.Bind(
                wx.EVT_COLLAPSIBLEPANE_CHANGED,
                self._al_cambiar_seccion,
            )

    def _al_cambiar_seccion(self, event):
        self.contenido.Layout()
        self.contenido.FitInside()
        self.Layout()
        event.Skip()


def mostrar_about(parent):
    parent = parent.GetTopLevelParent() if parent else None
    dialogo = AboutDialog(parent)
    dialogo.ShowModal()
    dialogo.Destroy()


class TestPanel(wx.Panel):
    def __init__(self, parent, log):
        self.log = log
        wx.Panel.__init__(self, parent, -1)

        b = wx.Button(self, -1, "sobre Ordmind 🧠", (50, 50))
        _estilo_boton(b)
        self.Bind(wx.EVT_BUTTON, self.OnButton, b)

    def OnButton(self, evt):
        mostrar_about(self)


#----------------------------------------------------------------------

def runTest(frame, nb, log):
    win = TestPanel(nb, log)
    return win

#----------------------------------------------------------------------


overview = """<html><body>
<h2><center>wx.AboutBox</center></h2>

This function shows the native standard about dialog containing the
information specified in info. If the current platform has a native
about dialog which is capable of showing all the fields in info, the
native dialog is used, otherwise the function falls back to the
generic wxWidgets version of the dialog.

</body></html>
"""


if __name__ == '__main__':
    import sys, os
    import run
    run.main(['', os.path.basename(sys.argv[0])] + sys.argv[1:])
