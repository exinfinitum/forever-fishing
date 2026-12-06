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

    # Create fishing journal
    # The index is used in the journal screen to navigate between pages
    idx = 1
    for fish in all_journal_fish:
        JournalPage(idx, fish, found= fish.kind != TYPE_SPECIAL)
        idx = idx + 1
