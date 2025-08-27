import threading

class H2O:
    def __init__(self):
        self.h_semaphore = threading.Semaphore(2)  # allow 2 hydrogens
        self.o_semaphore = threading.Semaphore(0)  # block oxygen until 2 Hs arrive
        self.lock = threading.Lock()
        self.h_count = 0

    def hydrogen(self, releaseHydrogen: 'Callable[[], None]') -> None:
        self.h_semaphore.acquire()
        releaseHydrogen()
        with self.lock:
            self.h_count += 1
            if self.h_count == 2:
                self.o_semaphore.release()  # oxygen can proceed

    def oxygen(self, releaseOxygen: 'Callable[[], None]') -> None:
        self.o_semaphore.acquire()
        releaseOxygen()
        with self.lock:
            self.h_count = 0  # reset after forming one H2O
            self.h_semaphore.release()
            self.h_semaphore.release()
