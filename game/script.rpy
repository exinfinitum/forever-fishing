# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define npc = Character("NPC")

init python:

    # state of the Journal
    journal_state = []


    class JournalPage(object):
        """
        Represents the current state of an individual journal page.
        """

        def __init__(self, page_no, fish, found=False):
                self.kind = "page"
                self.page_no = page_no
                self.fish = fish
                self.found = found

                journal_state.append(self)

    # Fishing journal, starting with the cover
    JournalPage(0, None, True)
    idx = 1
    for fish in full_fish:
        JournalPage(idx, fish, found= fish.kind != SPECIAL)
        idx = idx + 1


define journal_opened = False
define current_journal_page = 0

# Catch pool variables
define fish_spot_idx = 0
define fish_lure = 0



# The game starts here.

label start:

    scene dock

    npc "Placeholder for scene 2 - intro"

    npc "introduce journal"

    npc "note missing photos for some entries"

    scene

    jump fishing_loop

    return


label fishing_loop:
    if not journal_opened:
        npc "Since this is your first time fishing, you open the journal"
        call journal
    
    scene fishing map

    call screen fishing_spots(full_spots)
    $ fish_spot_idx = _return
    $ chosen_spot = full_spots[fish_spot_idx]
    
    scene expression chosen_spot.bg_image
    npc "You chose spot [chosen_spot.name]"

    window hide  # Hide the window and quick menu while in game
    $ bb_menu = False

    call screen fishgame

    $ bb_menu = True
    window show

    $ outcome = _return
    if outcome:
        npc "You caught the fish!"
    else:
        npc "It got away..."

    jump fishing_loop


label journal:
    $ journal_opened = True
    $ page = current_journal_page
    while page != -1:
        $ current_journal_page = page
        call screen sc_journal(page, journal_state)
        $ page = _return
    return
    

label fish_game:
    call screen sc_fish_game

label ending:
    npc "We look forward to seeing what you create with Ren'Py. Have fun!"
    window hide
    
    return

    
