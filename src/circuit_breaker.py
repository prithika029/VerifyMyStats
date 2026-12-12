import time


class CircuitBreaker:

    def __init__(self, threshold=3, cooldown=60):

        self.threshold = threshold
        self.cooldown = cooldown
        self.failures = 0
        self.opened_at = None

    def allow_request(self):

        if self.opened_at is None:
            return True

        if time.monotonic() - self.opened_at >= self.cooldown:
            return True

        return False

    def record_success(self):

        self.failures = 0
        self.opened_at = None

    def record_failure(self):

        self.failures += 1

        if self.failures >= self.threshold:
            self.opened_at = time.monotonic()

if __name__ == "__main__":

    breaker = CircuitBreaker()

    print("Before failures:", breaker.allow_request())

    for i in range(3):
        breaker.record_failure()

    print("After failures:", breaker.allow_request())

    breaker.record_success()

    print("After reset:", breaker.allow_request())