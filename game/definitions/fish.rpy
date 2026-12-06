init python:

    # A list of all fish for the journal
    all_journal_fish = []

    AREA_DOCKS = 0
    AREA_WEEDS = 1
    AREA_OCEAN = 2

    TYPE_NORMIE = 0
    TYPE_SPECIAL = 1
    TYPE_JUNK = 2

    class Fish(object):
        """
        Represents a catchable Fish
        """

        def __init__(self, name, desc, kind, exp, areas_found_in, img):
            self.name = name
            self.desc = desc
            self.kind = kind
            self.exp = exp
            self.img = img
            self.areas_found_in = areas_found_in

            if kind != TYPE_JUNK:
                all_journal_fish.append(self)

    # Normie fish
    FISH_SUNFISH = Fish(_("Sunfish"), _("TBD 1"), TYPE_NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/sunfish.png"))
    FISH_BASS = Fish(_("Bass"), _("TBD 2"), TYPE_NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/bass.png"))
    FISH_PIKE = Fish(_("Pike"), _("TBD 3"), TYPE_NORMIE, 10, [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN], Image("fish/taiyaki.png"))

    # Special fish
    FISH_DOCKSPECIAL = Fish(_("Dock Special"), _("TBD 4"), TYPE_SPECIAL, 10, [AREA_DOCKS], Image("fish/mysteryfish.png"))
    
    
    
    
    # Junk
    Fish(
        _("Shonk"),
        _("A soft, almost cuddly and adorable thing despite its resemblance to a fearsome oceanic predator. Often adopted by those who enjoy receiving, or who have taken efforts to transform into a more suitable form. Despite technically being a plush toy, most people treat it as not only alive, but a valued member of one's found family."),
        TYPE_JUNK,
        1,
        [AREA_OCEAN],
        Image("fish/taiyaki.png")
    ) 
    Fish(
        _("Booty"),
        _("A sunken wooden chest, ostensibly full of treasure. Upon opening it, however, it appears that whatever this chest once contained is now forever lost to Davy Jones' locker, and now only seaweed and barnacles remain."),
        TYPE_JUNK,
        1,
        [AREA_OCEAN],
        Image("fish/taiyaki.png")
    ) 
    JUNK_BOOT = Fish(
                    _("Boot"),
                    _("An old, water-worn piece of footwear. Useless, and definitely a questionable 'booty'. No doubt, a relic of an age when anglers were much more careless with their trash."),
                    TYPE_JUNK,
                    1,
                    [AREA_DOCKS, AREA_WEEDS, AREA_OCEAN],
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

    