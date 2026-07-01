
#!/usr/bin/env python

import wx
import wx.adv
from wx.lib.wordwrap import wordwrap

#----------------------------------------------------------------------

class TestPanel(wx.Panel):
    def __init__(self, parent, log):
        self.log = log
        wx.Panel.__init__(self, parent, -1)

        b = wx.Button(self, -1, "sobre Ordmind 🧠", (50,50))
        self.Bind(wx.EVT_BUTTON, self.OnButton, b)


    def OnButton(self, evt):
        info = wx.adv.AboutDialogInfo()
        info.Name = " OrdMind"
        info.Version = "1.0.0"
        info.Copyright = "(c) 2026 Yesica Soledad Gonzalez"
        info.Description = wordwrap(
            "A \"Ord Mind\" es una aplicacion creada en codigo abierto  "
           + "\"con Wxphyton\" para la materia de programacion orinetada a objetos "
            +" que busca ayudar con la organizacion de las tareas",
            
            350, wx.ClientDC(self))
        info.WebSite = ("https://github.com/SYGonzalez",)
        info.Developers = [ "alumna: Yesicas Soledad gonzalez",
                            "Profesor: Javier castillo",
                            "materia: programacion orientada a objetos" ]

        info.License = wordwrap(licenseText, 500, wx.ClientDC(self))

        # Then we call wx.AboutBox giving it that info object
        wx.adv.AboutBox(info)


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


licenseText = "Este programa es software libre: puede redistribuirlo y/o modificarlo bajo los términos de la Licencia General Pública de GNU publicada por la Free" \
"Software Foundation, ya sea la versión 3 de la Licencia, o (a su elección)cualquier versión posterior."

"Este programa se distribuye con la esperanza de que sea útil pero SIN"
"NINGUNA GARANTÍA; incluso sin la garantía implícita de MERCANTIBILIDAD o"
"CALIFICADA PARA UN PROPÓSITO EN PARTICULAR. Vea la Licencia General Pública"
"de GNU para más detalles."


if __name__ == '__main__':
    import sys,os
    import run
    run.main(['', os.path.basename(sys.argv[0])] + sys.argv[1:]) 