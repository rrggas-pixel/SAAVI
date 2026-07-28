"""
SAAVI Scheduler Manager
Release 0.4
"""

from apscheduler.schedulers.background import BackgroundScheduler


class SchedulerManager:
    """Manages the lifecycle of the application's scheduler."""

    def __init__(self):
        self.scheduler = BackgroundScheduler()

    def start(self):
        if not self.scheduler.running:
            self.scheduler.start()

    def shutdown(self):
        if self.scheduler.running:
            self.scheduler.shutdown(wait=False)

    @property
    def is_running(self):
        return self.scheduler.running