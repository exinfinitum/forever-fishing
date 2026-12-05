init python:

    # A list of all fish for the journal
    all_journal_fish = []

    # consistent with constants in spots.rpy
    AREA_DOCKS = 0
    AREA_WEEDS = 1
    AREA_OCEAN = 2

    TYPE_NORMIE = 0
    TYPE_SPECIAL = 1
    TYPE_JUNK = 2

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

            if kind != TYPE_JUNK:
                all_journal_fish.append(self)

    # Normie fish
    FISH_SUNFISH = Fish(_("Sunfish"), _("TBD 1"), TYPE_NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/taiyaki.png"))
    FISH_BASS = Fish(_("Bass"), _("TBD 2"), TYPE_NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/taiyaki.png"))
    FISH_PIKE = Fish(_("Pike"), _("TBD 3"), TYPE_NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/taiyaki.png"))

    # Special fish
    FISH_DOCKSPECIAL = Fish(_("Dock Special"), _("TBD 4"), TYPE_SPECIAL, 10, [AREA_DOCKS], Image("fish/mysteryfish.png"))

    # Junk fish
    JUNK_BOOT = Fish("Boot", "Boot desc", TYPE_JUNK, 1, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/taiyaki.png"))

