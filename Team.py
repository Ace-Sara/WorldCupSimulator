
# =========================================================
#                      TEAM
# =========================================================

class Team:
    """ Represents one national football team.
    Responsible only for storing team data. """

    # -----------------------------------------------------
    # Constructor
    # -----------------------------------------------------

    def __init__( self,name="",attack=0,defense=0,rank=0):

        # Identity

        self.name = name
        self.rank = rank

        # Ratings
        self.group = ""
        self.attack = attack
        self.defense = defense

        # Tournament Statistics

        self.played = 0
        self.wins = 0
        self.draws = 0
        self.losses = 0
        self.points = 0
        self.goal_for = 0
        self.goal_against = 0

    # -----------------------------------------------------
    # Properties
    # -----------------------------------------------------

    @property
    def overall(self):

        return round((self.attack + self.defense) / 2)

    @property
    def goal_difference(self):

        return self.goal_for - self.goal_against
    
    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------
    
    def update_statistics(self, goals_for ,goals_against,group_stage=True):
        """Update team statistics after a match."""
        self.played += 1
        self.goal_for += goals_for
        self.goal_against += goals_against

        if goals_for > goals_against:
            self.wins += 1
            if group_stage:
                self.points += 3

        elif goals_for == goals_against:
            self.draws += 1
            if group_stage:
                self.points += 1
        else:
            self.losses += 1

    def reset_statistics(self):
        """Reset all tournament statistics."""
        self.played = 0
        self.points = 0
        self.wins = 0
        self.draws = 0
        self.losses = 0
        self.goal_for = 0
        self.goal_against = 0

    # -----------------------------------------------------
    # Magic Methods
    # -----------------------------------------------------

    def __str__(self):
        return (f"{self.name}\n"
            f"Rank : {self.rank}\n"
            f"Attack : {self.attack}\n"
            f"Defense : {self.defense}\n"
            f"Overall : {self.overall}\n"
            f"Played : {self.played}\n"
            f"Points : {self.points}\n"
            f"Wins : {self.wins}\n"
            f"Draws : {self.draws}\n"
            f"Losses : {self.losses}\n"
            f"Goals For : {self.goal_for}\n"
            f"Goals Against : {self.goal_against}\n"
            f"Goal Difference : {self.goal_difference}")

    def __repr__(self):
        return f"Team(name='{self.name}', rank={self.rank})"

    def __lt__(self, other):
        return self.rank < other.rank