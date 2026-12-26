"""Capacity, limits, admission and retries. Time and chance are arguments, so everything can be tested."""
import math


def in_progress(rate, seconds):
    return rate * seconds


def copies_needed(rate, seconds, per_copy, target=0.7):
    return max(1, math.ceil(round(in_progress(rate, seconds) / (per_copy * target), 6)))


class TokenBucket:
    def __init__(self, rate, burst):
        self.rate, self.burst = rate, burst
        self.level, self.last = burst, 0.0

    def allow(self, now, cost=1):
        if now > self.last:
            self.level = min(self.burst, self.level + (now - self.last) * self.rate)
            self.last = now
        if cost > self.level:
            return False
        self.level -= cost
        return True


class FairLimiter:
    def __init__(self, rate, burst):
        self.rate, self.burst, self.buckets = rate, burst, {}

    def allow(self, customer, now, cost=1):
        bucket = self.buckets.setdefault(customer, TokenBucket(self.rate, self.burst))
        return bucket.allow(now, cost)


def admit(waiting, per_second, max_wait):
    return per_second > 0 and (waiting + 1) / per_second <= max_wait


def retry_delay(attempt, chance, base=1.0, cap=30.0, retry_after=0.0):
    return max(retry_after, chance * min(cap, base * 2 ** attempt))


def calls_per_request(fail, retries):
    return sum(fail ** i for i in range(retries + 1))
