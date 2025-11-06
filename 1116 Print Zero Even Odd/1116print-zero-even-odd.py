from threading import Condition

class ZeroEvenOdd:
    def __init__(self, n):
        self.n = n
        self.state = 0  # 0 -> zero's turn, 1 -> odd's turn, 2 -> even's turn
        self.cv = Condition()

    def zero(self, printNumber):
        for i in range(1, self.n + 1):
            with self.cv:
                while self.state != 0:
                    self.cv.wait()
                printNumber(0)
                self.state = 1 if i % 2 == 1 else 2
                self.cv.notify_all()

    def even(self, printNumber):
        for i in range(2, self.n + 1, 2):
            with self.cv:
                while self.state != 2:
                    self.cv.wait()
                printNumber(i)
                self.state = 0
                self.cv.notify_all()

    def odd(self, printNumber):
        for i in range(1, self.n + 1, 2):
            with self.cv:
                while self.state != 1:
                    self.cv.wait()
                printNumber(i)
                self.state = 0
                self.cv.notify_all()
