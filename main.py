"""
SAAVI OS V1
Release 0.2
"""

from datetime import datetime

from app.core.bootstrap import Bootstrap


def banner():

    print("=" * 50)
    print("SAAVI OS V1")
    print("=" * 50)


def main():

    banner()

    print()

    print("Starting SAAVI...")

    bootstrap = Bootstrap()

    bootstrap.start()

    print()

    print("Launch Time :", datetime.now())

    print()

    print("SAAVI is ready.")


if __name__ == "__main__":
    main()