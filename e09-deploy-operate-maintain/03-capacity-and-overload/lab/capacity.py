"""Capacity, limits, admission and retries. Time and chance are arguments, so everything can be tested."""
import math


def in_progress(rate, seconds):
    raise NotImplementedError("Little's law")


def copies_needed(rate, seconds, per_copy, target=0.7):
    raise NotImplementedError("in progress / (per_copy * target), rounded up, at least 1")


class TokenBucket:
    def __init__(self, rate, burst):
        self.rate, self.burst = rate, burst
        self.level, self.last = burst, 0.0

    def allow(self, now, cost=1):
        raise NotImplementedError("refill for the time passed (at most burst), then take cost or refuse")


class FairLimiter:
    def __init__(self, rate, burst):
        self.rate, self.burst, self.buckets = rate, burst, {}

    def allow(self, customer, now, cost=1):
        raise NotImplementedError("one TokenBucket per customer")


def admit(waiting, per_second, max_wait):
    raise NotImplementedError("is the expected wait acceptable?")


def retry_delay(attempt, chance, base=1.0, cap=30.0, retry_after=0.0):
    raise NotImplementedError("chance * min(cap, base * 2**attempt), at least retry_after")


def calls_per_request(fail, retries):
    raise NotImplementedError("1 + fail + fail**2 + ... up to retries")
