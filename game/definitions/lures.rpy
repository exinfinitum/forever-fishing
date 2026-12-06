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
    LURE_HOOK = Lure(_("Hook"), _("TODO desc"), 30)
    LURE_CRANKBAIT = Lure(_("Crankbait"), _("TODO desc"), 100)
    LURE_SHINY_SPINNER = Lure(_("Shiny Spinner"), _("TODO desc"), 100)
    LURE_CARROT = Lure(_("Carrot"), _("TODO desc"), 100)
    LURE_WIGGLER_JIG = Lure(_("Wiggler Jig"), _("TODO desc"), 100)
