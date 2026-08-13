define ar = Character("Arion", color="#a3c9ff")
define ly = Character("Lyraelle", color="#c9a3ff")
define va = Character("Vantor", color="#ff6b6b")
define narrator = Character(None, kind=nvl)

image bg crypt = Solid("#1a1410")
image bg archive = Solid("#2a2a35")
image bg cathedral_day = Solid("#e8dcc8")
image bg wine_cellar = Solid("#241418")
image bg tower_moonlit = Solid("#10101f")
image bg memory_flash = Solid("#3d0000")

label show_cg_placeholder(desc):
    show text "[CG: [desc]]" at truecenter with dissolve
    return
