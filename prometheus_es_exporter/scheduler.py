import time
import logging

log = logging.getLogger(__name__)


def schedule_job(scheduler, executor, interval, func, *args, **kwargs):
    """
    Schedule a function to be run on a fixed interval.

    Works with schedulers from the stdlib sched module.
    """

    def scheduled_run(scheduled_time, *args, **kwargs):
        pass

    next_scheduled_time = time.monotonic()
    scheduler.enterabs(time=next_scheduled_time,
                       priority=1,
                       action=scheduled_run,
                       argument=(next_scheduled_time, *args),
                       kwargs=kwargs)
