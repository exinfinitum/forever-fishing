init python:

    # A list of available lures
    all_lures = []

    class Lure(object):
        """
        Represents a Fishing Lure

        """

        def __init__(self, name, desc, min_exp):
            self.kind = "lure"
            self.name = name
            self.desc = desc
            self.min_exp = min_exp

            all_lures.append(self)

    
    LURE_WORM = Lure(_("Worm"), _("A basic and effective worm"), 0)
    LURE_LURE2 = Lure(_("Lure 2"), _("TBD 2"), 30)
    LURE_LURE3 = Lure(_("Lure 3"), _("TBD 3"), 100)

