import threading
import time
from queue import Empty, Queue
import random

class Request:
    def __init__(self, id, description):
        self.id = id
        self.description = description

class TaskManager:
    def __init__(self, generate_delay=2.0, process_delay=3.0):
        self.queue = Queue()
        self.request_id = 1
        self.generate_delay = generate_delay
        self.process_delay = process_delay
        self._running = threading.Event()

    def generate_request(self):
        request = Request(self.request_id, "Description of request #" + str(random.randint(1, 1000)))
        self.request_id += 1
        self.queue.put(request)
        print(f"[Generator] Generated request: {request.id} - {request.description}")

    def process_request(self):
        try:
            request = self.queue.get(timeout=0.1)
        except Empty:
            return
        print(f"[Processor] Processing request: {request.id} - {request.description}")
        time.sleep(self.process_delay)
        self.queue.task_done()
        print(f"[Processor] Finished request: {request.id} - {request.description}")

    def status(self):
        print(f"[Status] Queue size: {self.queue.qsize()}")

    def processing_loop(self):
        while self._running.is_set() or not self.queue.empty():
            if not self.queue.empty():
                self.process_request()
            else:
                time.sleep(0.1)

    def main(self):
        print("Task manager started. Press Ctrl+C to stop.")
        print(f"Generator delay: {self.generate_delay}s | Processor delay: {self.process_delay}s")
        self._running.set()
        processor = threading.Thread(target=self.processing_loop, daemon=True)
        processor.start()
        try:
            while self._running.is_set():
                self.generate_request()
                self.status()
                time.sleep(self.generate_delay)
        except KeyboardInterrupt:
            print("\nStop signal received. Draining queue...")
            self._running.clear()
            processor.join()
            print("Task manager shut down.")

if __name__ == "__main__":
    task_manager = TaskManager()
    task_manager.main()