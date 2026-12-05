# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define npc = Character("NPC")

init python:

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
        }
    }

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
    scene map_3

    if not journal_opened:
        npc "Since this is your first time fishing, you open the journal"
        call journal
    
    call screen fishing_spots(all_spots)
    $ fish_spot_idx = _return
    $ chosen_spot = all_spots[fish_spot_idx]
    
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

    # TODO: while the final fish isn't caught, loop
    # else, jump to the ending sequence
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

    
