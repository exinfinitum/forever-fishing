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

    FISHSPOT_DOCK = FishSpot(_("Dock"), _("TODO Dock desc -- writers req'd"), AREA_DOCKS, Image("bg/dock.png"))
    FISHSPOT_WEEDS = FishSpot(_("Weeds"), _("TODO Weeds desc -- writers req'd"), AREA_OPEN_WATER, Image("bg/weeds.png"))
    FISHSPOT_OPENWATER = FishSpot(_("Open Water"), _("TODO Open Water desc -- writers req'd"), AREA_WEEDS, Image("bg/open-water.png"))

    # put fish into locations
    # TODO: programmatically generate this table from the fish definitions
    catch_table = {
        FISHSPOT_DOCK : {
            LURE_WORM: [
                (FISH_BASS, 10), 
                (FISH_BLUEGILL, 20), 
                (FISH_PIKE, 10), 
                (JUNK_BOOT, 10)
            ],
            LURE_LURE2 : [
                (FISH_BASS, 20), 
                (FISH_BLUEGILL, 20), 
                (FISH_PIKE, 20), 
                (JUNK_BOOT, 5)
            ],
            LURE_LURE3 : [
                (FISH_BLUEGILL, 10),
                (FISH_FISH_FLOPS, 10)
            ]
        },
        FISHSPOT_WEEDS: {
            LURE_WORM: [],
            LURE_LURE2: [],
            LURE_LURE3: []
        },
        FISHSPOT_OPENWATER: {
            LURE_WORM: [],
            LURE_LURE2: [],
            LURE_LURE3: []
        }
    }