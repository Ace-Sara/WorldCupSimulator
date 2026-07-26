
# ==========================================================
# Student : Sara Salehi
# Student ID : 404130913
# Project : FIFA World Cup 2026 Simulator
# Course : Advanced Programming
# Date : 1405/05/02
# ==========================================================

"""
=========================================================
            FIFA WORLD CUP SIMULATOR
=========================================================
Project Architecture

main.py
│
└──────────────┐
               │
               ▼
      WorldCupSimulator
               │
 ┌─────────────┼───────────────────────────────┐
 │             │               │               │
 ▼             ▼               ▼               ▼
Team         Group           Match      KnockoutStage

========================================================="""
#from Team import Team #from Match import Match #from Group import  Group
from WorldCupSimulator import WorldCupSimulator

#import csv #import random #import numpy as np #import math #from collections import defaultdict

# =========================================================
#                       MAIN
# =========================================================


def main():

    #WorldCupSimulator().run()
    simulator = WorldCupSimulator()
    simulator.run()

if __name__ == "__main__":
    main()