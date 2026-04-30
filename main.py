#!/usr/bin/env -S bash -c '"$(dirname "$0")/venv/bin/python3" "$0" "$@"'
# The above shebang auto-uses the venv python. You can also run directly:
#   ./venv/bin/python3 main.py
"""
main.py — Entry point for the FSBO Scraper desktop application.

A professional-grade tool for scraping For Sale By Owner real estate
listings from sahibinden.com using undetected-chromedriver and CustomTkinter.

Usage:
    python main.py
"""

import sys
import os

# Ensure the project root is in the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import customtkinter as ctk
from gui.app_window import AppWindow


def main():
    """Initialize and run the FSBO Scraper application."""

    # ── Appearance Configuration ──
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("green")

    # ── Launch Application ──
    app = AppWindow()
    app.mainloop()


if __name__ == "__main__":
    main()
