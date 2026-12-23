import threading
import unittest

from concurrency import BoundedExecutor


class BoundedExecutorTests(unittest.TestCase):
    def test_returns_future_results(self):
        with BoundedExecutor(max_workers=2, max_in_flight=3) as executor:
            futures = [executor.submit(pow, value, 2) for value in range(5)]
            self.assertEqual([future.result() for future in futures], [0, 1, 4, 9, 16])

    def test_applies_back_pressure_until_a_task_finishes(self):
        started = threading.Event()
        release = threading.Event()
        second_submit_finished = threading.Event()

        def blocked_task():
            started.set()
            self.assertTrue(release.wait(2))
            return "first"

        executor = BoundedExecutor(max_workers=1, max_in_flight=1)
        first = executor.submit(blocked_task)
        self.assertTrue(started.wait(1))

        def submit_second():
            executor.submit(lambda: "second")
            second_submit_finished.set()

        submitter = threading.Thread(target=submit_second)
        submitter.start()
        self.assertFalse(second_submit_finished.wait(0.05))

        release.set()
        self.assertEqual(first.result(timeout=1), "first")
        self.assertTrue(second_submit_finished.wait(1))
        submitter.join(timeout=1)
        executor.shutdown()

    def test_admission_timeout_does_not_submit_work(self):
        started = threading.Event()
        release = threading.Event()
        executor = BoundedExecutor(max_workers=1, max_in_flight=1)

        def blocked_task():
            started.set()
            release.wait(1)

        first = executor.submit(blocked_task)
        self.assertTrue(started.wait(1))
        with self.assertRaises(TimeoutError):
            executor.submit(lambda: self.fail("task must not be submitted"), timeout=0.01)

        release.set()
        first.result(timeout=1)
        executor.shutdown()

    def test_task_exception_releases_capacity(self):
        with BoundedExecutor(max_workers=1, max_in_flight=1) as executor:
            failed = executor.submit(lambda: 1 / 0)
            with self.assertRaises(ZeroDivisionError):
                failed.result()
            self.assertEqual(executor.submit(lambda: "recovered").result(), "recovered")

    def test_shutdown_rejects_new_submissions(self):
        executor = BoundedExecutor(max_workers=1)
        executor.shutdown()
        with self.assertRaises(RuntimeError):
            executor.submit(lambda: None)

    def test_rejects_invalid_capacity(self):
        for value in (0, -1, True, 1.5):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    BoundedExecutor(max_workers=value)


if __name__ == "__main__":
    unittest.main()
