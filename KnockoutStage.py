


from Match import Match

from bidi.algorithm import get_display
from arabic_reshaper import reshape

def farsi(text):
    reshaped_text = reshape(text)
    bidi_text = get_display(reshaped_text)
    print(bidi_text)
# =========================================================
#                KNOCKOUT STAGE
# =========================================================

class KnockoutStage:
    """
    Responsible for knockout rounds.
    """

    # -----------------------------------------------------

    def __init__(self):

        self.round16 = []
        self.quarter_final = []
        self.semi_final = []
        #self.third_place = []
        self.final = []
        self.champion = None

    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    """Create knockout matches for a round."""
    def create_round(self , teams):

        return [Match(teams[i], teams[i+1], is_knockout=True)
            for i in range(0,len(teams),2)]
    
    def play_round(self,matches):
        """Play all matches of one knockout round."""
        winners = []
        for match in matches:
            winners.append(match.play())
            match.show_result()
        return winners
    
    #def create_next_round(self):

    def show_bracket(self):
        """Display the knockout bracket."""

        rounds = [ ("یک هشتم نهایی", self.round16),
            ("یک چهارم نهایی", self.quarter_final),
            ("نیمه نهایی", self.semi_final),
            ("فینال", self.final) ]

        farsi("\n===== براکت حذفی =====")
        for title, matches in rounds:

            farsi(f"\n===== {title} =====")
            for match in matches:
                match.show_result()

        if self.champion:
            farsi(f"\nقهرمان جام جهانی: {self.champion.name}")

    def get_champion(self):
        return self.champion