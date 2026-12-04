init python:

    # A list of available lures
    full_lures = []

    class Lure(object):
        """
        Represents a Fishing Lure

        """

        def __init__(self, name, desc):
            self.kind = "lure"
            self.name = name
            self.desc = desc

            full_lures.append(self)

    Lure(_("Worm"), _("A basic and effective worm"))
    Lure(_("Lure 2"), _("TBD 2"))
    Lure(_("Lure 3"), _("TBD 3"))