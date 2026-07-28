"""
SAAVI OS
Release 0.3
"""

from datetime import datetime

from app.core.bootstrap import Bootstrap
from app.core.version import BANNER, APP_VERSION


def banner():

    print("=" * 50)
    print(BANNER)
    print("=" * 50)


def main():

    banner()

    print()

    print(f"Starting SAAVI {APP_VERSION}...")

    bootstrap = Bootstrap()

    bootstrap.start()

    print()

    print("Launch Time :", datetime.now())

    print()

    print("SAAVI is ready.")


if __name__ == "__main__":
    main()