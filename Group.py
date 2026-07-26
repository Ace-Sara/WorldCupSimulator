


from Match import Match
import random

from bidi.algorithm import get_display
from arabic_reshaper import reshape

def farsi(text):
    reshaped_text = reshape(text)
    bidi_text = get_display(reshaped_text)
    print(bidi_text)
    
# =========================================================
#                     GROUP
# =========================================================

class Group:

    """ Responsible for one World Cup group. """
    # -----------------------------------------------------

    def __init__(self, group_name):

        self.name = group_name
        self.teams = []

    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def add_team(self, team):
        """Add one team to the group."""

        self.teams.append(team)
        team.group = self.name

    #def generate_matches(self):

    def play_all_matches(self):
        """Play every match in the group."""

        for i in range(len(self.teams)):
            for j in range(i + 1, len(self.teams)):

                match = Match(self.teams[i],self.teams[j])
                match.play()
                match.show_result()

    def get_ranking(self):
        """Return teams sorted by FIFA rules."""

        self.teams.sort(key=lambda team: (
            team.points,team.goal_difference,team.goal_for,random.random()
            ), reverse=True)

        return self.teams
    
    def advance_teams(self):
        """Return the top two teams."""

        return self.get_ranking()[:2]
    
    def show_table(self):
        """Print the group standings."""

        self.get_ranking()
        farsi(f"\n===== گروه {self.name} =====")
        print("-" * 50)

        farsi(
            f"{'تیم':<15}"
            f"{'بازی':>5}"
            f"{'برد':>5}"
            f"{'مساوی':>6}"
            f"{'باخت':>5}"
            f"{'گل زده':>8}"
            f"{'گل خورده':>9}"
            f"{'تفاضل':>7}"
            f"{'امتیاز':>8}")
        print("-" * 50)

        for team in self.teams:
            print(
                f"{team.name:<15}"
                f"{team.played:>4}"
                f"{team.wins:>4}"
                f"{team.draws:>4}"
                f"{team.losses:>4}"
                f"{team.goal_for:>5}"
                f"{team.goal_against:>5}"
                f"{team.goal_difference:>5}"
                f"{team.points:>6}")

    def reset_group(self):
        for team in self.teams:
            team.reset_statistics()