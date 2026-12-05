init python:

    # A list of available fishing spots
    full_spots = []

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

            full_spots.append(self)

    DOCK = FishSpot(_("Dock"), _("Dock desc"), 0, Image("bg/dock.png"))
    WEEDS = FishSpot(_("Weeds"), _("Weeds desc"), 1, Image("bg/weeds.png"))
    OPEN_WATER = FishSpot(_("Open Water"), _("Open water desc"), 2, Image("bg/open-water.png"))