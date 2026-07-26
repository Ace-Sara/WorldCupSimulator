
import random
import numpy as np

from bidi.algorithm import get_display
from arabic_reshaper import reshape

def farsi(text):
    reshaped_text = reshape(text)
    bidi_text = get_display(reshaped_text)
    print(bidi_text)

# =========================================================
#                     MATCH
# =========================================================

class Match:
    """ Responsible for simulating one football match. """

    # -----------------------------------------------------

    def __init__(self, team1 , team2, is_knockout=False):

        self.team1 = team1
        self.team2 = team2
        self.goal1 = 0
        self.goal2 = 0
        self.winner = None
        #self.extra_time = False
        self.penalty = False
        self.penalty_score1 = 0
        self.penalty_score2 = 0
        self.is_knockout = is_knockout  # if play in the 16_1 / T

    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def play(self):
        """Play a match and return the winner."""
        self._play_normal_time()

        if self.goal1 > self.goal2:
            self.winner = self.team1

        elif self.goal2 > self.goal1:
            self.winner = self.team2

        elif self.is_knockout:
            self._play_extra_time()

            if self.goal1 > self.goal2:
                self.winner = self.team1

            elif self.goal2 > self.goal1:
                self.winner = self.team2

            else:
                self._play_penalty()

        self._update_statistics()

        if self.winner is None:
            self.winner = random.choice([self.team1, self.team2])
        return self.winner

    """Display the final match result."""

    def show_result(self):

        if self.penalty:

            farsi(f"{self.team1.name} {self.goal1}-{self.goal2} "
                f"({self.penalty_score1}-{self.penalty_score2} پنالتی) "
                f"{self.team2.name} "
                f"-> برنده: {self.winner.name}" )

        else:

            result = self.winner.name if self.winner else "مساوی"
            farsi( f"{self.team1.name} {self.goal1}-{self.goal2} "
                f"{self.team2.name} "
                f"-> برنده: {result}")
    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    def _calculate_lambda(self):

        lambda1 = ((self.team1.attack / 100) * 1.5
            +(1 - self.team2.defense / 100) * 0.8)
        
        lambda2 = ( (self.team2.attack / 100) * 1.5
            +(1 - self.team1.defense / 100) * 0.8)
        return lambda1, lambda2

    def _generate_goals(self, lam):
            
        return np.random.poisson(lam)

    def _play_normal_time(self):

        lambda1, lambda2 = self._calculate_lambda()
        self.goal1 = self._generate_goals(lambda1)
        self.goal2 = self._generate_goals(lambda2)

    def _play_extra_time(self):

        lambda1, lambda2 = self._calculate_lambda()
        lambda1 /= 3  #lambda1 *= 1/3 # =*0/33
        lambda2 /= 3  #lambda2 *= 1/3 # =*0/33
        self.goal1 += self._generate_goals(lambda1)
        self.goal2 += self._generate_goals(lambda2) 
        #self.extra_time = True

    def _play_penalty(self):

        p1 = 0.75 + (self.team1.attack -self.team2.defense) / 250
        p2 = 0.75 + (self.team2.attack -self.team1.defense) / 250
        p1 = max(0.6, min(0.9, p1))
        p2 = max(0.6, min(0.9, p2))
        penalty1 = 0
        penalty2 = 0

        # -------------------------
        # First 5 Penalties
        # -------------------------

        for i in range(5):

            if random.random() < p1:
                penalty1 += 1

            if random.random() < p2:
                penalty2 += 1

        # -------------------------
        # Sudden Death
        # -------------------------

        while penalty1 == penalty2:

            goal1 = random.random() < p1
            goal2 = random.random() < p2

            if goal1 and not goal2:
                penalty1 += 1
                break

            elif goal2 and not goal1:
                penalty2 += 1
                break

        # -------------------------
        # Save Result
        # -------------------------
        self.penalty = True
        self.penalty_score1 = penalty1
        self.penalty_score2 = penalty2

        self.winner = self.team1 if penalty1 > penalty2 else self.team2        

    def _update_statistics(self):
        group_stage = not self.is_knockout
        self.team1.update_statistics( self.goal1,self.goal2,group_stage)
        self.team2.update_statistics(self.goal2, self.goal1 ,group_stage)