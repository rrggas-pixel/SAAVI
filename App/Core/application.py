"""
SAAVI Application
Release 0.5
"""

from app.core.bootstrap import Bootstrap


class Application:
    """
    Main application controller.
    Responsible for starting and stopping SAAVI.
    """

    def __init__(self):
        self.bootstrap = Bootstrap()

    def start(self):
        self.bootstrap.start()

    def shutdown(self):
        """
        Gracefully stop all running services.
        """
        if self.bootstrap.scheduler:
            self.bootstrap.scheduler.shutdown()