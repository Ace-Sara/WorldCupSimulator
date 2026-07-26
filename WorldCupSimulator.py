
from Team import Team
from Match import Match
from Group import  Group
from KnockoutStage import KnockoutStage

import csv
import random
from collections import defaultdict
from tqdm import tqdm

from bidi.algorithm import get_display
from arabic_reshaper import reshape

def farsi(text):
    reshaped_text = reshape(text)
    bidi_text = get_display(reshaped_text)
    print(bidi_text)
# =========================================================
#              WORLD CUP SIMULATOR
# =========================================================

class WorldCupSimulator:
    """ Main controller of the whole project.

    Responsibilities
    • Load CSV
    • Create Teams
    • Create Pots
    • Draw Groups
    • Play Tournament
    • Collect Statistics
    • Run 1000 Simulations """

    # -----------------------------------------------------

    def __init__(self):

        self.teams = []
        self.pots = []
        self.groups = []
        self.knockout = None
        self.statistics = defaultdict(int)

    # -----------------------------------------------------
    # Data
    # -----------------------------------------------------

    def load_csv(self, filename="worldcup_2026_teams.csv"):
        """Load all teams from a CSV file."""
        self.teams.clear()

        try:
            with open(filename, "r", encoding="utf-8") as file:

                reader = csv.DictReader(file)
                for row in reader:

                    self.teams.append(Team(row["name"],int(row["attack"]),
                            int(row["defense"]),int(row["rank"])))
        except FileNotFoundError:
            farsi(f"خطا: فایل {filename} پیدا نشد.")
            return False

        except (KeyError, ValueError):
            farsi("فرمت فایل CSV اشتباه است.")
            return False

        return True
    # -----------------------------------------------------
    # Group Stage
    # -----------------------------------------------------

    def create_pots(self):
        """Divide teams into four seeding pots."""

        self.teams.sort(key=lambda team: team.rank)
        self.pots = [self.teams[i:i+8] for i in range(0, 32, 8)]

    def draw_groups(self):
        """Randomly assign one team from each pot to every group."""
        
        self.groups.clear()
        for pot in self.pots:
            random.shuffle(pot)

        for i in range(8):
            group = Group(chr(65 + i))
            for pot in self.pots:
                group.add_team(pot[i])

            self.groups.append(group)

    def play_group_stage(self):
        """Play all group matches and return qualified teams."""

        qualified = []
        for group in self.groups:
            farsi(f"\n===== گروه {group.name} =====")
            group.play_all_matches()
            group.show_table()
            qualified.extend(group.advance_teams())

        return qualified

    # -----------------------------------------------------
    # Knockout
    # -----------------------------------------------------

    def play_knockout_stage(self,qualified):
        """Run all knockout rounds and return the champion."""
         
        self.knockout = KnockoutStage()

        farsi("\n===== یک هشتم نهایی =====")

        firsts = qualified[::2]      # A1, B1, C1, D1, ...
        seconds = qualified[1::2]    # A2, B2, C2, D2, ...

        self.knockout.round16 = [

            Match(firsts[0], seconds[1], True),   # A1 vs B2
            Match(firsts[2], seconds[3], True),   # C1 vs D2
            Match(firsts[4], seconds[5], True),   # E1 vs F2
            Match(firsts[6], seconds[7], True),   # G1 vs H2

            Match(firsts[1], seconds[0], True),   # B1 vs A2
            Match(firsts[3], seconds[2], True),   # D1 vs C2
            Match(firsts[5], seconds[4], True),   # F1 vs E2
            Match(firsts[7], seconds[6], True)    # H1 vs G2
        ]
        winners = self.knockout.play_round(self.knockout.round16)
    
        farsi("\n===== یک چهارم نهایی =====")      
        self.knockout.quarter_final = self.knockout.create_round(winners)
        winners = self.knockout.play_round(self.knockout.quarter_final)

        farsi("\n===== نیمه نهایی =====")
        self.knockout.semi_final = self.knockout.create_round(winners)
        winners = self.knockout.play_round(self.knockout.semi_final)

        farsi("\n===== فینال =====")
        self.knockout.final = self.knockout.create_round(winners)
        winners = self.knockout.play_round(self.knockout.final)

        self.knockout.champion = winners[0]

        farsi(f"\nقهرمان  : {self.knockout.champion.name}")

        return self.knockout.champion

    # -----------------------------------------------------
    # Simulation
    # -----------------------------------------------------

    def simulate_once(self):
        """Run one complete tournament."""

        self._reset_tournament()
        self.create_pots()
        self.draw_groups()
        qualified = self.play_group_stage()

        if not qualified:
            return None

        return self.play_knockout_stage(qualified)
    
    def simulate_many(self, num_simulations=1000):
        """Run multiple tournaments and collect statistics."""

        self.statistics.clear()
        if num_simulations <= 0:
            farsi("خطا: تعداد شبیه سازی باید بیشتر از صفر باشد.")            
            return
        
        for _ in tqdm(range(num_simulations), desc="Simulating", unit="simulation"):
            champion = self.simulate_once()
            self.statistics[champion.name] += 1

        self.show_statistics(num_simulations)

    # -----------------------------------------------------
    # Statistics
    # -----------------------------------------------------

    def show_statistics(self, total):
        """Display championship percentages."""

        farsi(f"\nشبیه سازی {total} بار انجام شد.\n")
        ranking = sorted(self.statistics.items(),
            key=lambda item: item[1],reverse=True )

        for name, wins in ranking:

            percent = wins * 100 / total
            farsi(f"{name:<15} درصد قهرمانی: {percent:.1f}%")

    # -----------------------------------------------------
    # Helpers
    # -----------------------------------------------------

    #def _poisson(self):

    def _reset_tournament(self):

        for team in self.teams:
            team.reset_statistics()

        self.groups.clear()
        self.knockout = None

    # -----------------------------------------------------
    # User Interface
    # -----------------------------------------------------

    def menu(self):
        """Display the main menu."""
        
        farsi("""
            ===== شبیه ساز جام جهانی ۲۰۲۶ =====

            ۱)       بارگذاری تیم‌ها از فایل CSV
            ۲) قرعه‌کشی گروه‌ها (سیدبندی خودکار)
            ۳)   اجرای مرحله گروهی و نمایش جدول
            ۴)    اجرای کامل جام و نمایش قهرمان
            ۵)  شبیه‌سازی چندباره و درصد قهرمانی
            ۶)  نمایش براکت حذفی آخرین شبیه‌سازی
            ۷)خروج """)


    def run(self):
        """Start the interactive simulator."""
        while True:

            self.menu()
            choice = input("\n choice :")
            if choice == "1":
                if self.load_csv():
                    farsi("تیم ها با موفقیت بارگذاری شدند.")
                else :
                    farsi("خطا: فرمت فایل CSV اشتباه است.")


            elif choice == "2":
                if  self.teams:
                    self.create_pots()
                    self.draw_groups()
                    farsi("گروه‌ها با موفقیت ساخته شدند.")
                else:
                    farsi("خطا: ابتدا تیم‌ها را بارگذاری کنید.")

            elif choice == "3":
                if self.groups:
                    self.play_group_stage()
                else:
                    farsi("خطا: ابتدا گروه‌ها را قرعه‌کشی کنید.")

            elif choice == "4":
                champion = self.simulate_once()
                farsi(f"\nقهرمان : {champion.name}")

            elif choice == "5":
                try:
                    num = int(input("تعداد شبیه سازی (پیش فرض 1000): ") or 1000)                       
                    self.simulate_many(num) if num > 0 else farsi("خطا: تعداد شبیه‌سازی باید بیشتر از صفر باشد.")
                except ValueError:
                    farsi("خطا: هنوز مسابقه‌ای اجرا نشده است.")

            elif choice == "6":
                self.knockout.show_bracket() if self.knockout else farsi("خطا: هنوز مسابقه‌ای اجرا نشده است.")

            elif choice == "7":
                farsi("خدا نگهدار")
                break

            else:
                farsi("انتخاب خارج از منو") 
