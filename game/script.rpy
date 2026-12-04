# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define npc = Character("NPC")

init python:

    # A list of available fishing spots
    full_spots = []

    # A list of available lures
    full_lures = []

    # A list of all fish
    full_fish = []


    class FishSpot(object):
        """
        Represents a Fishing Spot

        """

        def __init__(self, name, desc, idx):
            self.kind = "spot"
            self.name = name
            self.desc = desc
            self.idx = idx

            full_spots.append(self)


    class Lure(object):
        """
        Represents a Fishing Lure

        """

        def __init__(self, name, desc):
            self.kind = "lure"
            self.name = name
            self.desc = desc

            full_lures.append(self)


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


    Lure(_("Worm"), _("A basic and effective worm"))
    Lure(_("Lure 2"), _("TBD 2"))
    Lure(_("Lure 3"), _("TBD 3"))

    Fish(_("Sunfish"), _("TBD 1"), 10)
    Fish(_("Bass"), _("TBD 2"), 10)
    Fish(_("Pike"), _("TBD 3"), 10)
    Fish(_("Dock Special"), _("TBD 4"), 10, True)

    FishSpot(_("Dock"), _("Dock desc"), 0)
    FishSpot(_("Weeds"), _("Weeds desc"), 1)
    FishSpot(_("Open Water"), _("Open water desc"), 2)




define fish_first_time = True

# Catch pool variables
define fish_spot = 0
define fish_lure = 0



# The game starts here.

label start:

    scene bg room

    npc "Placeholder for scene 2 - intro"

    npc "introduce journal"

    npc "note missing photos for some entries"

    jump fishing_loop

    return

    
    # Scene 3

label fishing_loop:
    if fish_first_time:
        npc "Placeholder open journal"
        # jump journal
    
    call screen fishing_spots(full_spots)
    $ fish_spot_idx = _return

    npc "You chose spot [full_spots[fish_spot_idx].name]"
    
    jump ending


    
label journal:
    call screen sc_journal



label ending:
    npc "We look forward to seeing what you create with Ren'Py. Have fun!"
    window hide
    
    return

    
