"""
==================================================
SAAVI OS V1
Main Entry Point
==================================================
"""

from datetime import datetime


def print_banner():

    print("=" * 50)
    print("            SAAVI OS V1")
    print("=" * 50)


def startup():

    print_banner()

    print("\nStarting SAAVI...\n")

    print("✓ Loading configuration")

    print("✓ Initializing logger")

    print("✓ Preparing runtime")

    print("✓ Startup complete")

    print("\nLaunch Time :", datetime.now())

    print("\nSAAVI is ready.\n")


if __name__ == "__main__":

    startup()