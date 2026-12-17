class Countdown:
    def __init__(self, start):
        self.current = start

    # __iter__ and __next__


for n in Countdown(3):
    print(n)
print("Lift off!")
