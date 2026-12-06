init python:

    # A list of all fish for the journal
    all_journal_fish = []

    AREA_DOCKS = 0
    AREA_WEEDS = 1
    AREA_OPEN_WATER = 2

    TYPE_NORMIE = 0
    TYPE_SPECIAL = 1
    TYPE_JUNK = 2

    class Fish(object):
        """
        Represents a catchable Fish
        """

        def __init__(self, name, desc, kind, exp, areas_found_in, img, img_x=300, img_y=300):
            self.name = name
            self.desc = desc
            self.kind = kind
            self.exp = exp
            self.areas_found_in = areas_found_in
            self.img = img
            self.img_x = img_x
            self.img_y = img_y

            if kind != TYPE_JUNK:
                all_journal_fish.append(self)

    # Everywhere fish -- not supported in MVP
    # FISH_SALMON = Fish(_("Salmon"), _("Fish found everywhere in bodies of water, from small streams to oceans. Can be prepared many different ways for consumption, all of which are considered delicious in their own way."), TYPE_NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OPEN_WATER], Image("fish/taiyaki.png")) # image req'd. 

    # Dock fish
    # Normie
    FISH_BLUEGILL = Fish(
        _("Bluegill"), 
        _("This round bodied panfish is found in many freshwater ecosystems in the central and eastern United States. In gets its name from the deep blue spot on it gill cover. They come in many vibrant colors."), 
        TYPE_NORMIE, 
        10, 
        [AREA_DOCKS], 
        Image("fish/bluegill.png"), 
        int(700*0.50), 
        int(511*0.50)
    )
    FISH_BASS = Fish(
        _("Bass"), 
        _("A common freshwater fish that is frequently caught for sport. Not known for its musical talents, nor any ability to make noise for that matter. What, did you think that this was some kind of instrument?"), 
        TYPE_NORMIE, 
        20, 
        [AREA_DOCKS], 
        Image("fish/bass.png"), 
        int(716*0.75), 
        int(250*0.75)
    )
    FISH_KOI = Fish(
        _("Koi"), 
        _("A beautiful (and historically accurate) orange and blue Kōhaku. One of the varieties of the carp specie that have been bred since the Middle Ages"), 
        TYPE_NORMIE, 
        10, 
        [AREA_DOCKS], 
        Image("fish/koi.png"),
        int(899*0.50),
        int(733*0.50)
    )
    # Special
    FISH_FISH_FLOPS = Fish(
        _("Fish Flops"), 
        _("A fish wearing beach footwear. How this fish managed to grow the appendages needed to stuff them into the flip-flops, let alone walk along the bottom of the water with them, we may never know. Perhaps it occurred over millions of years and countless generations, and in another million years we may one day see their descendants walking on land."), 
        TYPE_SPECIAL, 
        30, 
        [AREA_DOCKS], 
        Image("fish/fishflops.png"),
        int(1474*0.35),
        int(1002*0.35)
    )
    
    # Weeds fish
    # Normie
    FISH_CARP = Fish(
        _("Grass Carp"), 
        _("An herbivorous freshwater fish, Grass Carp laze about in the weeds as their prey is abundent and stuck in place. They have been used by New Zealand as aquatic weed control. Effective against Rock type"), 
        TYPE_NORMIE, 
        20, 
        [AREA_WEEDS], 
        Image("fish/grass_carp.png"),
        int(3300*0.15),
        int(2550*0.15)
    )
    FISH_MUSKIE = Fish(
        _("Tiger Muskie"), 
        _("This quick growing predator is a hybrid of a Muskellunge and Northen Pike. Combining the strong feeding drive of the Pike with the size and power of a Muskie, Tiger Muskies are favored by sports fisherfolks for the difficulty of the catch."), 
        TYPE_NORMIE, 
        30, 
        [AREA_WEEDS], 
        Image("fish/muskie.png"),
        int(3300*0.15),
        int(2550*0.15)
    )
    FISH_PUFFER = Fish(
        _("Pufferfish"), 
        _("This fish has beak-like teeth to chomp through the shells of slams, crabs, and other invertebrates. They puff up by rapidly swallowing water to get too big to eat."), 
        TYPE_NORMIE, 
        20, 
        [AREA_WEEDS], 
        Image("fish/pufferfish.png"),
        int(3300*0.15),
        int(2550*0.15)
    )
    # Special
    FISH_GHOTI = Fish(
        _("Ghoti"),
        _("While most laypeople would contend that this is not a fish, the general consensus of scientists is that this is, in fact, a fish. The fact that you caught this, that it is a living creature that dwells in water, and in fact exists due to enouGH wOmen in moTIon, proves that point."), 
        TYPE_SPECIAL, 
        10,
        [AREA_WEEDS], 
        Image("fish/ghoti.png"),
        int(3300*0.15),
        int(2550*0.15)
    )
    # FISH_SEA_HORSE = Fish(
    #     _("Sea Horse"), 
    #     _("After leaving show business, Edward P. Horse took up snorkeling as a hobby."),
    #     TYPE_SPECIAL,
    #     100,
    #     [AREA_WEEDS],
    #     Image("fish/mysteryfish.png")
    # ) # image req'd. backup since we already have Ghoti for Weeds special fish

    # Open Water fish
    # Normie
    FISH_SOLE = Fish(
        _("Sole"), 
        _("These flatfish love to settle into the sand at the bottom of the ocean. It is one of the most overfished species in the world"), 
        TYPE_NORMIE, 
        50, 
        [AREA_OPEN_WATER], 
        Image("fish/sole.png"),
        int(1139*0.40),
        int(769*0.40)
    )
    FISH_MARLIN = Fish(
        _("Marlin"), 
        _("A sleek bodied ocean predator, Marlin are able to reach speeds of up to 25 mph! Their dorsal fin is shaped like a sail. This helps reduce drag and steady their sword like bill when hunting."), 
        TYPE_NORMIE, 
        100, 
        [AREA_OPEN_WATER], 
        Image("fish/marlin.png"),
        int(3300*0.15),
        int(2550*0.15)
    )
    FISH_SMELT = Fish(
        _("Smelt"), 
        _("These small silvery fish a common in the North American Great Lakes. Some species live most of their lives in the ocean, retuning to freshwater to spawn"), 
        TYPE_NORMIE, 
        10, 
        [AREA_OPEN_WATER], 
        Image("fish/smelt.png"),
        int(3300*0.15),
        int(2550*0.15)
    )
    # Special
    FISH_TURBO = Fish(
        _("Turbofish"), 
        _("A fish with almost crustacean-like characteristics and rust-colored scales. Originally beloved by crafty women who have undertaken the measures of transformation, sadly most have been hunted to near extinction by wealthy men first for shady alternative money, and now for brain-melting slop."), 
        TYPE_SPECIAL, 
        100, 
        [AREA_OPEN_WATER], 
        Image("fish/turbofish.png"),
        int(1920*0.30),
        int(1080*0.30)
    )
    
    # Junk
    Fish(
        _("Shonk"),
        _("A soft, almost cuddly and adorable thing despite its resemblance to a fearsome oceanic predator. Often adopted by those who enjoy receiving, or who have taken efforts to transform into a more suitable form. Despite technically being a plush toy, most people treat it as not only alive, but a valued member of one's found family."),
        TYPE_JUNK,
        1,
        [AREA_OPEN_WATER],
        Image("fish/taiyaki.png") # TODO: image req'd
    ) 
    Fish(
        _("Booty"),
        _("A sunken wooden chest, ostensibly full of treasure. Upon opening it, however, it appears that whatever this chest once contained is now forever lost to Davy Jones' locker, and now only seaweed and barnacles remain."),
        TYPE_JUNK,
        1,
        [AREA_OPEN_WATER],
        Image("fish/taiyaki.png") # TODO: image req'd
    ) 
    JUNK_BOOT = Fish(
                    _("Boot"),
                    _("An old, water-worn piece of footwear. Useless, and definitely a questionable 'booty'. No doubt, a relic of an age when anglers were much more careless with their trash."),
                    TYPE_JUNK,
                    1,
                    [AREA_DOCKS, AREA_WEEDS, AREA_OPEN_WATER],
                    Image("fish/boot.png")
                ) 
    Fish(
        _("Bass"),
        _("A waterlogged electric bass. Found in the weeds as it softly played a smooth jazz bass line"),
        TYPE_JUNK,
        1,
        [AREA_WEEDS],
        Image("fish/taiyaki.png") # TODO: image req'd
    ) 
    Fish(
        _("Fish Crackers"),
        _("A discarded bag of cheese-flavored fish-shaped crackers. It is said that their creators remember..."),
        TYPE_JUNK,
        1,
        [AREA_WEEDS],
        Image("fish/taiyaki.png") # TODO: image req'd
    ) 
    Fish(
        _("Seaweed"),
        _("Not actually weed, but rather a kind of algae. Occasionally used in food, but more often than not just annoys anglers by stealing their baits...like it has with yours just now."),
        TYPE_JUNK,
        1,
        [AREA_WEEDS],
        Image("fish/taiyaki.png") # TODO: image req'd
    ) 
    Fish(
        _("Danish Dorsalfins"),
        _("Discarded bag of a popular fish shaped candy, but from a different country."),
        TYPE_JUNK,
        1,
        [AREA_DOCKS],
        Image("fish/taiyaki.png") # TODO: image req'd
    ) 
    Fish(
        _("Bucket"),
        _("An abandoned metal bucket, probably once used to hold fish. If only it was full of fish..."),
        TYPE_JUNK,
        1,
        [AREA_DOCKS],
        Image("fish/taiyaki.png") # TODO: image req'd
    )
    Fish(
        _("Phishing scam"),
        _("Your credit card has been compromised! As a precaution, we've locked your credit card. Please call 419-555-6969 and tell the operator your bank account number, PIN, password, full name, date of birth, social security number, and mother's maiden name."),
        TYPE_JUNK,
        1,
        [AREA_DOCKS],
        Image("fish/taiyaki.png") # TODO: image req'd
    )

    
