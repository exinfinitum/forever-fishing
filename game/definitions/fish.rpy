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

    # Dock fish
    # Normie
    FISH_BLUEGILL = Fish(_("Bluegill"), _("This round bodied panfish is found in many freshwater ecosystems in the central and eastern United States. In gets its name from the deep blue spot on it gill cover. They come in many vibrant colors."), TYPE_NORMIE, 10, [AREA_DOCKS], Image("fish/bluegill.png"), int(700*0.50), int(511*0.50))
    FISH_BASS = Fish(_("Bass"), _("A common freshwater fish that is frequently caught for sport. Not known for its musical talents, nor any ability to make noise for that matter. What, did you think that this was some kind of instrument?"), TYPE_NORMIE, 10, [AREA_DOCKS], Image("fish/bass.png"), int(716*0.75), int(250*0.75))
    FISH_KOI = Fish(_("Koi"), _("A beautiful (and historically accurate) orange and blue Kōhaku. One of the varieties of the carp specie that have been bred since the Middle Ages"), TYPE_NORMIE, 10, [AREA_DOCKS], Image("fish/koi.png"))
    # Special
    FISH_FISH_FLOPS = Fish(_("Fish Flops"), _("A fish wearing beach footwear. How this fish managed to grow the appendages needed to stuff them into the flip-flops, let alone walk along the bottom of the water with them, we may never know. Perhaps it occurred over millions of years and countless generations, and in another million years we may one day see their descendants walking on land."), TYPE_SPECIAL, 10, [AREA_DOCKS], Image("fish/mysteryfish.png")) # TODO: image -- artist req'd
    
    # Weeds fish
    # Normie
    # 1
    # 2
    # 3
    # Special
    # 1

    # Open Water fish
    # Normie
    # 1
    # 2
    # 3
    # Special
    # 1
    
    
    # Junk
    Fish(
        _("Shonk"),
        _("A soft, almost cuddly and adorable thing despite its resemblance to a fearsome oceanic predator. Often adopted by those who enjoy receiving, or who have taken efforts to transform into a more suitable form. Despite technically being a plush toy, most people treat it as not only alive, but a valued member of one's found family."),
        TYPE_JUNK,
        1,
        [AREA_OPEN_WATER],
        Image("fish/taiyaki.png")
    ) 
    Fish(
        _("Booty"),
        _("A sunken wooden chest, ostensibly full of treasure. Upon opening it, however, it appears that whatever this chest once contained is now forever lost to Davy Jones' locker, and now only seaweed and barnacles remain."),
        TYPE_JUNK,
        1,
        [AREA_OPEN_WATER],
        Image("fish/taiyaki.png")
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
        _("A waterlogged elecrtic bass. Found in the weeds as it softly played a smooth jazz bass line"),
        TYPE_JUNK,
        1,
        [AREA_WEEDS],
        Image("fish/taiyaki.png")
    ) 
    Fish(
        _("Fish Crackers"),
        _("A discarded bag of cheese-flavored fish-shaped crackers. It is said that their creators remember..."),
        TYPE_JUNK,
        1,
        [AREA_WEEDS],
        Image("fish/taiyaki.png")
    ) 
    Fish(
        _("Seaweed"),
        _("Not actually weed, but rather a kind of algae. Occasionally used in food, but more often than not just annoys anglers by stealing their baits...like it has with yours just now."),
        TYPE_JUNK,
        1,
        [AREA_WEEDS],
        Image("fish/taiyaki.png")
    ) 
    Fish(
        _("Danish Dorsalfins"),
        _("Discarded bag of a popular fish shaped candy, but from a different country."),
        TYPE_JUNK,
        1,
        [AREA_DOCKS],
        Image("fish/taiyaki.png")
    ) 
    Fish(
        _("Bucket"),
        _("An abandoned metal bucket, probably once used to hold fish. If only it was full of fish..."),
        TYPE_JUNK,
        1,
        [AREA_DOCKS],
        Image("fish/taiyaki.png")
    )
    Fish(
        _("Phishing scam"),
        _("Your credit card has been compromised! As a precaution, we've locked your credit card. Please call 419-555-6969 and tell the operator your bank account number, PIN, password, full name, date of birth, social security number, and mother's maiden name."),
        TYPE_JUNK,
        1,
        [AREA_DOCKS],
        Image("fish/taiyaki.png")
    )

    