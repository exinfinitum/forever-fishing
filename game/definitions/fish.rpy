init python:

    # A list of all fish
    full_fish = []
    catchables = []

    NORMIE = 0
    SPECIAL = 1

    AREA_DOCKS = 0
    AREA_WEEDS = 1
    AREA_OCEAN = 2

    class Fish(object):
        """
        Represents a catchable Fish
        """

        def __init__(self, name, desc, kind, exp, areas_found_in, img):
            self.name = name
            self.desc = desc
            self.kind = kind
            self.exp = exp
            self.img = img
            self.areas_found_in = areas_found_in

            full_fish.append(self)
            catchables.append(self)

    Fish(_("Sunfish"), _("TBD 1"), NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/taiyaki.png"))
    Fish(_("Bass"), _("TBD 2"), NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/taiyaki.png"))
    Fish(_("Pike"), _("TBD 3"), NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/taiyaki.png"))

    Fish(_("Dock Special"), _("TBD 4"), SPECIAL, 10, [AREA_DOCKS], Image("fish/mysteryfish.png"))

    class Junk(object):
        """
        Represents other catchables
        """

        def __init__(self, name, desc, areas_found_in, img):
            self.name = name
            self.desc = desc
            self.img = img
            self.areas_found_in = areas_found_in

            catchables.append(self)
    
    Junk("Boot", "Boot desc", [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/taiyaki.png"))

