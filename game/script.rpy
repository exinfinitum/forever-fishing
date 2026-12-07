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
                elif FISH_GHOTI == outcome and not self.has_weeds_fish:
                    self.has_weeds_fish = True
                    self.change += 1
                    self.fishspots.append(FISHSPOT_OPENWATER)
                    new_loc = FISHSPOT_OPENWATER
                elif FISH_TURBO == outcome and not self.has_openwater_fish:
                    self.has_openwater_fish = True
                    self.change += 1
                    new_loc = True
            return (new_lure, new_loc)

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
default docks_visit = False
default weeds_visit = False
default openwater_visit = False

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
        show journal_found
        npc "It looks like the previous owner of this journal was making their own fishing almanack."
        npc "There's lots of fish details in here...\n\nBut also some {b}missing photos!{/b}"
        hide journal_found
        call journal from _call_journal
        show camera_0
        npc "It would be a shame to leave it unfinished.\n\nI hope I have enough film to get shots of all the missing fish!"
        hide camera_0
    scene    

    jump fishing_loop

    return


label fishing_loop:

    stop music fadeout 0.5
    if player.change == 1:
        play music "bg_loop_1.wav" fadein 1.0 loop volume 0.5
        scene map_2
        if not weeds_visit:
            $ weeds_visit = True
            npc "That picture turned out great!" 
            npc "The old-timers at the bait shop asked where I caught my fish.\nI didn't want to tell them.\nI don't really know why. Maybe when I show them the next batch of pictures."
            npc "I am going to see what is lurking in the weeds today.\n\nI have brought extra supplies with how thirsty I have been feeling lately."
            npc "The fog has moved out a bit.\n\nI hope to get better lighting today!"
    elif player.change == 2:
        play music "bg_loop_2.wav" fadein 1.0 loop volume 0.5
        scene map_3
        if not openwater_visit:
            $ openwater_visit = True
            npc "Finally, I can get out to the open water and find the best fish!"
            npc "Being out here, just the water and sky, seems like home."
            npc "Maybe it's the quietest, maybe the time in nature, or maybe just getting to spend time with the fish."
            npc "I hope I don't lose the camera in the water. I have been kinda clumsy lately.\n\nAnyway, time to fish!"   
    else:
        play music "bg_loop_0.wav" fadein 1.0 loop volume 0.5
        scene map_1
        if not docks_visit:
            $ docks_visit = True
            npc "It is a really foggy day. I think I will start at the docks."
    

    call screen sc_fishing_spots(player.fishspots)
    $ fish_spot_idx = _return
    $ chosen_spot = all_spots[fish_spot_idx]
    
    scene expression chosen_spot.bg_image

    call screen sc_lures(player.lures)
    $ chosen_lure = _return

    $ fish_attempt = pick_fish(catch_table[chosen_spot].get(chosen_lure, []))
    if fish_attempt is None:
        npc "You didn't get any bites"
        jump fishing_loop
    
    $ bb_menu = False
    stop music
    call fish_minigame(fish_attempt, player.exp, player.change) from _call_fish_minigame
    $ bb_menu = True
    
    $ outcome = _return

    if type(outcome) is Fish:
        $ (new_lure, new_loc) = player.handle_outcome(outcome, all_lures)

        if player.change == 1:
            play music "bg_loop_1.wav" fadein 0.5 loop volume 0.5
        elif player.change == 2:
            play music "bg_loop_2.wav" fadein 0.5 loop volume 0.5   
        else:
            play music "bg_loop_0.wav" fadein 0.5 loop volume 0.5
    
        if outcome.kind == TYPE_JUNK:
            npc "Aww, it was just junk!"
        else:
            npc "I caught a fish!"

        call screen sc_catch(outcome, player.change)
        
        if new_loc: 
            call screen sc_camera(player.change)
        
        if player.has_openwater_fish:
            jump ending
        
        if new_lure:
            npc "I'm ready to try some new lures!"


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
        call screen sc_journal(page, journal_state, player)
        $ page = _return
    return


label ending:
    stop music fadeout 0.1
    play music "bg_loop_ending.wav" fadein 0.5 loop volume 0.5
    npc "As I see the last picture developed, I see it in a new point of view."
    npc "The want for water, the clumsiness with my hands...."
    npc "I am now the fish in the picture!"
    npc "I don't feel scared, or happy, or really much of anything about it. Seems fishing."
    npc "What I do know is that I have found all the fishes out there.\n\nThe entire underwater world is here to explore."
    npc "I am going to stop writing now, I have fish things to do!" 

    window hide
    call screen sc_credits()
    
    return

    
