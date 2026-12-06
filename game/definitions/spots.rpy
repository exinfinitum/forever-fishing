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

    FISHSPOT_DOCK = FishSpot(_("Dock"), _("Dock desc"), AREA_DOCKS, Image("bg/dock.png"))
    FISHSPOT_WEEDS = FishSpot(_("Weeds"), _("Weeds desc"), AREA_OCEAN, Image("bg/weeds.png"))
    FISHSPOT_OPENWATER = FishSpot(_("Open Water"), _("Open water desc"), AREA_WEEDS, Image("bg/open-water.png"))

    # put fish into locations
    # TODO: programmatically generate this table from the fish definitions
    catch_table = {
        FISHSPOT_DOCK : {
            LURE_WORM: [
                (FISH_BASS, 10), 
                (FISH_SUNFISH, 20), 
                (FISH_PIKE, 10), 
                (JUNK_BOOT, 10)
            ],
            LURE_LURE2 : [
                (FISH_BASS, 20), 
                (FISH_SUNFISH, 20), 
                (FISH_PIKE, 20), 
                (JUNK_BOOT, 5)
            ],
            LURE_LURE3 : [
                (FISH_SUNFISH, 10),
                (FISH_DOCKSPECIAL, 10)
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