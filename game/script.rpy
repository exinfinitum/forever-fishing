# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define npc = Character("")

init python:

    class PlayerState(object):
        """
        A class to track the player's current state
        """

        def __init__(self):
            self.exp = 0
            self.lures = [LURE_WORM]
            self.fishspots = [FISHSPOT_DOCK]
            self.change = 0
            self.has_dock_fish = False
            self.has_weeds_fish = False
            self.has_openwater_fish = False

        def handle_outcome(self, outcome : Fish, all_lures):
            self.exp += outcome.exp
            
            new_lure = False
            new_loc = False

            for lure in all_lures:
                if self.exp >= lure.min_exp and lure not in self.lures:
                    self.lures.append(lure)
                    new_lure = lure
            
            if outcome.kind == TYPE_SPECIAL:
                if FISH_FISH_FLOPS == outcome and not self.has_dock_fish:
                    self.has_dock_fish = True
                    self.change += 1
                    self.fishspots.append(FISHSPOT_WEEDS)
                    new_loc = FISHSPOT_WEEDS
                elif FISH_SEA_HORSE == outcome and not self.has_weeds_fish:
                    self.has_weeds_fish = True
                    self.change += 1
                    self.fishspots.append(FISHSPOT_OPENWATER)
                    new_loc = FISHSPOT_OPENWATER
                elif FISH_TURBO == outcome and not self.has_openwater_fish:
                    self.has_openwater_fish = True
                    self.change += 1
            return new_lure, new_loc

    def pick_fish(eligible):
        if len(eligible) < 1:
            return None

        # add up all catchable weights
        sum_weights = 0
        for (fish, weight) in eligible:
            sum_weights += weight

        # pick the fish
        pick = renpy.random.randint(1, sum_weights)

        # find the fish
        current_weight = 0;
        for (fish, weight) in eligible:
            if current_weight + weight >= pick:
                return fish
            current_weight += weight
        
        return None


    
default player = PlayerState()

default journal_opened = False
default current_journal_page = 0

# Catch pool variables
default fish_spot_idx = 0
default fish_lure = 0


# The game starts here.

label start:
    
    scene dock

    play music "bg_loop_0.wav" fadein 0.5 loop volume 0.5

    npc "After shoveling snow all winter, I bought my first camera."
    npc "It's secondhand, but the shop owner assured me it was one of a kind."
    image camera = Image("images/camera/camera_found.png")
    show camera_found

    npc "It came with a fishing journal and a bunch of film!\n\nI will {i}finally{/i} be able to show everyone all the amazing fish I catch."
    npc "They will have to believe me now!"

    hide camera_found

    if not journal_opened:
        npc "It looks like the previous owner of this journal was making their own fishing almanack."
        npc "There's lots of fish details in here...\n\nBut also some {b}missing photos!{/b}"
        call journal

        npc "It would be a shame to leave it unfinished.\n\nI hope I have enough film to get shots of all the missing fish!"
    scene    

    jump fishing_loop

    return


label fishing_loop:

    stop music fadeout 0.5
    if player.change == 1:
        play music "bg_loop_1.wav" fadein 1.0 loop volume 0.5
        scene map_2
    elif player.change == 2:
        play music "bg_loop_1.wav" fadein 1.0 loop volume 0.5
        scene map_3
    else:
        play music "bg_loop_0.wav" fadein 1.0 loop volume 0.5
        scene map_1
    

    call screen fishing_spots(player.fishspots)
    $ fish_spot_idx = _return
    $ chosen_spot = all_spots[fish_spot_idx]
    
    scene expression chosen_spot.bg_image
    npc "You chose spot [chosen_spot.name]"

    # TODO choose lure
    call screen sc_lures(player.lures)
    $ chosen_lure = _return
    npc "You chose lure [chosen_lure.name]"

    $ fish_attempt = pick_fish(catch_table[chosen_spot].get(chosen_lure, []))
    if fish_attempt is None:
        npc "You didn't get any bites"
        jump fishing_loop
    
    $ bb_menu = False

    call fish_minigame(fish_attempt, player.exp)

    $ bb_menu = True
    
    $ outcome = _return

    if type(outcome) is Fish:
        npc "You caught the [outcome.name]"
        $ new_lure, new_loc = player.handle_outcome(outcome, all_lures)

        if new_lure:
            npc "You unlocked a new lure!"
        elif new_loc: 
            npc "You unlocked a new fishing location"
        
        if player.has_openwater_fish:
            jump ending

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


label ending:
    npc "FIN"
    window hide
    
    return

    
