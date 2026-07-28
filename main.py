"""
SAAVI OS
Release 0.5
"""

from datetime import datetime

from app.core.application import Application
from app.core.version import BANNER, APP_VERSION


def banner():
    print("=" * 50)
    print(BANNER)
    print("=" * 50)


def main():

    banner()

    print()
    print(f"Starting SAAVI {APP_VERSION}...")

    app = Application()

    try:
        app.start()

        print()
        print("Launch Time :", datetime.now())
        print()
        print("SAAVI is ready.")

    except KeyboardInterrupt:
        print("\nShutting down SAAVI...")

    finally:
        app.shutdown()


if __name__ == "__main__":
    main()