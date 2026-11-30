"""Packs UI/Luau into one Roblox XML model: UI/AFTERSKY_UI.rbxmx

AFTERSKY_UI (LocalScript, the bootstrap)
  Theme, NumberFormat, Util, Input, KitMap, DataProvider, ControlHints, Hotbar, MenuBar, TouchControls, HUD, Router (ModuleScripts)
  Menus (Folder): StatsMenu, SkillTreeMenu, StarShopMenu, InventoryMenu, ConstellationsMenu, TitlesMenu, JournalMenu, ForgeMenu, SettingsMenu
Drag it into StarterPlayer > StarterPlayerScripts (or StarterGui).
"""
import os
from xml.sax.saxutils import escape

ROOT = "/workspace/lead-radar-deploy/AFTERSKY_Assets/UI/"
LUAU = ROOT + "Luau/"
OUT = ROOT + "AFTERSKY_UI.rbxmx"

MODULES = ["Theme", "NumberFormat", "Util", "Input", "KitMap", "DataProvider", "ControlHints", "Hotbar", "MenuBar", "TouchControls", "HUD", "Router"]
MENUS = ["StatsMenu", "SkillTreeMenu", "StarShopMenu", "InventoryMenu", "ConstellationsMenu", "TitlesMenu", "JournalMenu", "ForgeMenu", "SettingsMenu"]

ref = [0]


def referent():
    ref[0] += 1
    return "RBX%08X" % ref[0]


def cdata(src):
    return "<![CDATA[" + src.replace("]]>", "]]]]><![CDATA[>") + "]]>"


def script_item(cls, name, src, indent, children=""):
    pad = "\t" * indent
    extra = '%s\t\t<bool name="Disabled">false</bool>\n' % pad if cls == "LocalScript" else ""
    return (
        f'{pad}<Item class="{cls}" referent="{referent()}">\n'
        f'{pad}\t<Properties>\n'
        f'{pad}\t\t<string name="Name">{escape(name)}</string>\n'
        f"{extra}"
        f'{pad}\t\t<ProtectedString name="Source">{cdata(src)}</ProtectedString>\n'
        f'{pad}\t</Properties>\n'
        f"{children}"
        f"{pad}</Item>\n"
    )


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def main():
    kids = ""
    for m in MODULES:
        kids += script_item("ModuleScript", m, read(LUAU + m + ".lua"), 2)
    menu_kids = ""
    for m in MENUS:
        menu_kids += script_item("ModuleScript", m, read(LUAU + "Menus/" + m + ".lua"), 3)
    kids += (
        f'\t\t<Item class="Folder" referent="{referent()}">\n'
        f'\t\t\t<Properties>\n\t\t\t\t<string name="Name">Menus</string>\n\t\t\t</Properties>\n'
        f"{menu_kids}"
        f"\t\t</Item>\n"
    )
    body = script_item("LocalScript", "AFTERSKY_UI", read(LUAU + "AFTERSKY_UI.client.lua"), 1, kids)
    xml = (
        '<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
        'xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">\n'
        "\t<Meta name=\"ExplicitAutoJoints\">true</Meta>\n"
        f"{body}"
        "</roblox>\n"
    )
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(xml)
    print("wrote", OUT, len(xml), "bytes,", len(MODULES) + len(MENUS) + 1, "scripts")


if __name__ == "__main__":
    main()
