init python:

    # A list of all fish
    full_fish = []

    class Fish(object):
        """
        Represents a catchable Fish
        """

        def __init__(self, name, desc, exp, is_special=False):
            self.kind = "fish"
            self.name = name
            self.desc = desc
            self.exp = exp
            self.is_special = is_special

            full_fish.append(self)

    Fish(_("Sunfish"), _("TBD 1"), 10)
    Fish(_("Bass"), _("TBD 2"), 10)
    Fish(_("Pike"), _("TBD 3"), 10)
    Fish(_("Dock Special"), _("TBD 4"), 10, True)
