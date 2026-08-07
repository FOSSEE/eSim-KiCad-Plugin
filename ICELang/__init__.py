import os
import sys
import pcbnew

_PLUGIN_DIR = os.path.dirname(__file__)
if _PLUGIN_DIR not in sys.path:
    sys.path.insert(0, _PLUGIN_DIR)

os.environ.setdefault("ICELANG_ROOT", _PLUGIN_DIR)


class ICELangPlugin(pcbnew.ActionPlugin):
    def defaults(self):
        self.name = "ICELang Compiler"
        self.category = "Schematic Generation"
        self.description = "Compile .ilang to .kicad_sch and .cir"
        self.show_toolbar_button = True

    def Run(self):
        import wx
        from pathlib import Path
        from main import main

        with wx.FileDialog(
            None,
            "Open ICELang source file",
            wildcard="ICELang files (*.ilang)|*.ilang",
            style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST
        ) as dlg:
            if dlg.ShowModal() == wx.ID_CANCEL:
                return
            ilang_path = dlg.GetPath()

        output_dir = str(Path(ilang_path).parent / "output")
        main(ilang_path, output_dir)

        wx.MessageBox(
            f"Compiled successfully!!.\nOutput: {output_dir}",
            "ICELang", wx.OK | wx.ICON_INFORMATION
        )


ICELangPlugin().register()
