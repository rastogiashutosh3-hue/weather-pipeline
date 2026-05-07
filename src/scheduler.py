import schedule
import time

class SchedulerService:

    def __init__(self, pipeline, cities):
        self.pipeline = pipeline
        self.cities = cities

    def start(self):

        schedule.every(1).hours.do(
            self.pipeline.run_pipeline,
            self.cities
        )

        while True:
            schedule.run_pending()
            time.sleep(1)