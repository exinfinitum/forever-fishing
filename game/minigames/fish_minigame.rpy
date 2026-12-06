### FISH MINIGAME
# Based on the QTE Tutorial made by: papiersam/r_sami on LemmaSoft Forum

init python:

    class FishLogic(object):
        """
        A simple class for encapsulating game catch logic
        """

        def __init__(self, seq_num, react_time, max_time, triggers):
            self.seq_num = seq_num
            self.react_time = react_time
            self.max_time = max_time
            self.triggers = triggers

    class FishTrigger(object):
        """
        A simple class for tracking fish game trigger properties
        """

        def __init__(self, key, coords, on_image, off_image):
            self.key = key
            self.int_coords = coords
            self.on_image = on_image
            self.off_image = off_image

        def coords(self):
            if self.int_coords == None:
                return renpy.random.randint(5,7)*.1, renpy.random.randint(5,7)*.1
            return self.int_coords
    
    KEY_UP = FishTrigger("K_UP", (0.6, 0.5), Image("images/game/up.png"), Image("images/game/up_outline.png"))
    KEY_DOWN = FishTrigger("K_DOWN", (0.6, 0.7), Image("images/game/down.png"), Image("images/game/down_outline.png"))
    KEY_LEFT = FishTrigger("K_LEFT", (0.5, 0.6), Image("images/game/left.png"), Image("images/game/left_outline.png"))
    KEY_RIGHT = FishTrigger("K_RIGHT", (0.7, 0.6), Image("images/game/right.png"), Image("images/game/right_outline.png"))

    KEY_UP_FLIP = FishTrigger("K_UP", (0.6, 0.7), Image("images/game/up.png"), Image("images/game/up_outline.png"))
    KEY_DOWN_FLIP = FishTrigger("K_DOWN", (0.6, 0.5), Image("images/game/down.png"), Image("images/game/down_outline.png"))
    KEY_LEFT_FLIP = FishTrigger("K_LEFT", (0.7, 0.6), Image("images/game/left.png"), Image("images/game/left_outline.png"))
    KEY_RIGHT_FLIP = FishTrigger("K_RIGHT", (0.5, 0.6), Image("images/game/right.png"), Image("images/game/right_outline.png"))

    KEY_UP_RAND = FishTrigger("K_UP", None, Image("images/game/up.png"), Image("images/game/up_outline.png"))
    KEY_DOWN_RAND = FishTrigger("K_DOWN", None, Image("images/game/down.png"), Image("images/game/down_outline.png"))
    KEY_LEFT_RAND = FishTrigger("K_LEFT", None, Image("images/game/left.png"), Image("images/game/left_outline.png"))
    KEY_RIGHT_RAND = FishTrigger("K_RIGHT", None, Image("images/game/right.png"), Image("images/game/right_outline.png"))

    TRIGGERS = [KEY_UP, KEY_DOWN, KEY_LEFT, KEY_RIGHT]
    TRIGGERS_FLIP = [KEY_UP_FLIP, KEY_DOWN_FLIP, KEY_LEFT_FLIP, KEY_RIGHT_FLIP]
    TRIGGERS_RAND = [KEY_UP_RAND, KEY_DOWN_RAND, KEY_LEFT_RAND, KEY_RIGHT_RAND]

    LOGIC_JUNK = FishLogic(5, 1.0, 1.0, TRIGGERS)
    LOGIC_EASY = FishLogic(13, 1.0, 1.0, TRIGGERS)
    LOGIC_MEDIUM = FishLogic(20, 0.9, 0.9, TRIGGERS+TRIGGERS_FLIP)
    LOGIC_HARD = FishLogic(25, 0.7, 0.7, TRIGGERS_RAND)


label fish_minigame(fish_attempt, player_exp, change):
    if change == 3:
        show rodreel_3
    elif change == 2:
        show rodreel_2
    elif change == 1:
        show rodreel_1
    else:
        show rodreel_0
    
    # ACTION!
    play music battle volume 0.5 loop
    play sound action
    $ renpy.pause(2, hard=True)

    $ outcome = 1
    $ num_hit = 0
    $ num_miss = 0
    $ allowed_misses = 2

    if fish_attempt.kind == TYPE_JUNK:
        $ fish_logic = LOGIC_JUNK
    elif fish_attempt.kind == TYPE_SPECIAL:
        $ fish_logic = LOGIC_HARD
    elif fish_attempt.exp < 25:
        $ fish_logic = LOGIC_EASY
    else:
        $ fish_logic = LOGIC_MEDIUM

    $ seq_num = fish_logic.seq_num
    $ react_time = fish_logic.react_time
    $ max_time = fish_logic.max_time
    $ rand_idx = renpy.random.randint(0,len(fish_logic.triggers)-1)
    
    call fish_qte_setup(react_time, max_time, 0.01, fish_logic.triggers[rand_idx]) from _call_fish_qte_setup

    # repeat qte until number of inputs is reached or 3 misses
    while num_hit < seq_num and num_miss < allowed_misses:
        
        call fish_qte_setup(react_time, max_time, 0.01, fish_logic.triggers[rand_idx]) from _call_fish_qte_setup_1
        $ outcome = _return

        if outcome == 1:
            $ num_hit += 1
        else:
            $ num_miss += 1
        $ rand_idx = renpy.random.randint(0,3)

    stop music
    if change == 3:
        hide rodreel_3
    elif change == 2:
        hide rodreel_2
    elif change == 1:
        hide rodreel_1
    else:
        hide rodreel_0

    if num_miss < allowed_misses:
        return fish_attempt
    else:
        return False

#########################################
#########################################
#'''
#"Function"/pseudo-function
#calls the qte screen
#parameters are:
#    - amount of time given
#    - total amount of time (is usually the same as above)
#    - timer decreasing interval
#    - the key/keyboard input to hit in the quick time event
#    - the x alignment of the bar/box
#    - the y alignment of the bar/box
#'''

label fish_qte_setup(time_start, time_max, interval, trigger_obj):

    $ time_start = time_start
    $ time_max = time_max
    $ interval = interval
    $ trigger_key = trigger_obj.key
    $ (x_align, y_align) = trigger_obj.coords()
    $ button_img = trigger_obj.on_image

    call screen fish_qte_keyboard
    # call screen fish_qte_click

    return _return


screen fish_qte_keyboard:
    #key input qte

    timer interval repeat True action If(time_start > 0.0, true=SetVariable('time_start', time_start - interval), false=[Return(0), Hide('fish_qte_keyboard')])
    # timer, using variables from label qte_setup
    # false is the condition if the timer runs out - and this will be reached if the user doesn't get hit the key on time

    # TODO sfx for hit vs miss
    key trigger_key action (Play("sound", "audio/sfx/splash-001.wav"), Return(1))
    if trigger_key == "K_UP":
        key "K_DOWN" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
        key "K_LEFT" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
        key "K_RIGHT" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
    elif trigger_key == "K_DOWN":
        key "K_UP" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
        key "K_LEFT" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
        key "K_RIGHT" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
    elif trigger_key == "K_LEFT":
        key "K_UP" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
        key "K_DOWN" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
        key "K_RIGHT" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
    elif trigger_key == "K_RIGHT":
        key "K_UP" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
        key "K_DOWN" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
        key "K_LEFT" action (Play("sound", "audio/sfx/splash-002.wav"), Return(0))
    
    vbox:
        xalign x_align
        yalign y_align
        spacing 25
        # vbox arrangement

        button:
            action Return(0) #miss
            xalign 0
            xysize 100, 100
            background button_img 

        bar:
            value AnimatedValue(time_start, time_max)
            xalign 0
            xmaximum 120
            if time_start < (time_max * 0.25):
                left_bar "#f00"
                # this is the part that changes the colour to red if the time reaches less than 25%


screen fish_qte_click:
    #click qte

    button:
        action Return(0) #miss
        align 0.5, 0.5
        background "images/game/transparent.png"
        #to add a click sensor *outside* of button (if player presses outside button area) and return false


    timer interval repeat True action If(time_start > 0.0, true=SetVariable('time_start', time_start - interval), false=[Return(0), Hide('fish_qte_click')])
    #see above

    vbox:
        xalign x_align yalign y_align spacing 25

        button:
            action Return(1)
            xalign 0.5
            xysize 100, 100
            background Animation("#000", 0.5, "#fff", 0.5) #change to image, etc
            activate_sound "sounds/hit.mp3"
            #same function as the key input


        bar:
            value AnimatedValue(time_start, time_max)
            xalign 0.5
            xmaximum 300
            if time_start < (time_max * 0.25):
                left_bar "#f00"
