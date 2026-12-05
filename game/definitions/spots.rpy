init python:

    # A list of available fishing spots
    all_spots = []

    AREA_DOCKS = 0
    AREA_WEEDS = 1
    AREA_OCEAN = 2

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