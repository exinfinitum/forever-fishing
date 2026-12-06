init python:

    # A list of available fishing spots
    all_spots = []

    class FishSpot(object):
        """
        Represents a Fishing Spot

        """

        def __init__(self, name, desc, idx, bg_image):
            self.kind = "spot"
            self.name = name
            self.desc = desc
            self.idx = idx
            self.bg_image = bg_image

            all_spots.append(self)

    FISHSPOT_DOCK = FishSpot(_("Dock"), _("TODO Dock desc req'd"), AREA_DOCKS, Image("bg/dock.png"))
    FISHSPOT_WEEDS = FishSpot(_("Weeds"), _("TODO Weeds desc req'd"), AREA_WEEDS, Image("bg/weeds.png"))
    FISHSPOT_OPENWATER = FishSpot(_("Open Water"), _("TODO Open Water desc req'd"), AREA_OPEN_WATER, Image("bg/open-water.png"))

    # put fish into locations
    # TODO: programmatically generate this table from the fish definitions

default catch_table = {
        FISHSPOT_DOCK : {
            LURE_WORM: [
                (FISH_BASS, 10), 
                (FISH_BLUEGILL, 20), 
                (FISH_KOI, 10)
            ],
            LURE_CRANKBAIT : [
                (FISH_BASS, 10), 
                (FISH_BLUEGILL, 10), 
                (FISH_KOI, 10),
                (JUNK_BOOT, 5),
                (JUNK_FISH_CRACKER, 5)
            ],
            LURE_HOOK : [
                (JUNK_BOOT, 5),
                (FISH_FISH_FLOPS, 10)
            ]
        },
        FISHSPOT_WEEDS: {
            LURE_WORM: [
                (FISH_PUFFER, 10),
                (JUNK_FISH_CRACKER, 5),
                (JUNK_SEAWEED, 5)
            ],
            LURE_HOOK : [
                (JUNK_SEAWEED, 5)
            ],
            LURE_SHINY_SPINNER: [
                (FISH_CARP, 10),
                (FISH_MUSKIE, 10),
                (JUNK_FISH_CRACKER, 5),
                (JUNK_SEAWEED, 5)
            ],
            LURE_CARROT: [
                (FISH_GHOTI, 10),
                (JUNK_FISH_CRACKER, 5)
            ]
        },
        FISHSPOT_OPENWATER: {
            LURE_WORM: [
                (FISH_SOLE, 10),
                (FISH_SMELT, 10),
                (JUNK_PHISH, 10)
            ],
            LURE_HOOK : [
                (JUNK_PHISH, 5)
            ],
            LURE_SHINY_SPINNER: [
                (JUNK_PHISH, 5)
            ],
            LURE_WIGGLER_JIG: [
                (FISH_SOLE, 10),
                (FISH_MARLIN, 10),
                (JUNK_PHISH, 5)
            ],
            LURE_CRANKBAIT: [
                (FISH_TURBO, 10),
                (JUNK_PHISH, 5)
            ]
        }
    }