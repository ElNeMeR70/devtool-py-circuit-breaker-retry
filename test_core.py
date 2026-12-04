import unittest
from core import CircuitBreaker, backoff_schedule

class TestCircuitBreaker(unittest.TestCase):
    def test_state_transitions(self):
        cb = CircuitBreaker(failure_threshold=2, recovery_timeout=5.0)
        def fail(): raise ValueError("boom")
        with self.assertRaises(ValueError): cb.call(fail, now=1.0)
        with self.assertRaises(ValueError): cb.call(fail, now=2.0)
        self.assertEqual(cb.state, "OPEN")
        with self.assertRaises(RuntimeError): cb.call(lambda: "ok", now=3.0)
        self.assertEqual(cb.call(lambda: "recovered", now=8.0), "recovered")
        self.assertEqual(cb.state, "CLOSED")
        self.assertEqual(backoff_schedule(3, 100, 1000, True), [100, 200, 400])

if __name__ == "__main__":
    unittest.main()
