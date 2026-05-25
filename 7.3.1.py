
class RationalError(ZeroDivisionError):
    def __init__(self, message):
        self.message = message

    def __str__(self):
        return self.message

class Rational:
    def __init__(self, a, b = 1):
        if isinstance(a, Rational):
            self.a = a.a
            self.b = a.b
            self.r = a.r
        elif isinstance(a, str):
            c = ""
            s = a[0]
            i = 1
            while s != '/':
                c += s
                s = a[i]
                i += 1
            b = ""
            s = ''
            while i < len(a):
                s = a[i]
                b += s
                i += 1
            c = int(c)
            b = int(b)
            if b == 0:
                raise RationalError("Знаменник не повинен бути нулем")
            self.a = abs(c)
            self.b = abs(b)
            d = self._nsd(self.a, self.b)
            if c * b  >= 0:
                self.a //= d
            else:
                self.a //= -d
            self.b //= d
            self.r = f'{self.a} / {self.b}'
        else:
            if b == 0:
                raise RationalError("Знаменник не повинен бути нулем")
            self.a = abs(a)
            self.b = abs(b)
            d = self._nsd(self.a, self.b)
            if a * b  >= 0:
                self.a //= d
            else:
                self.a //= -d
            self.b //= d
            self.r = f'{self.a} / {self.b}'
    def _nsd(self, a, b):
        while b != 0:
            r = a % b
            a = b
            b = r
        return a

if __name__ == '__main__':
    r1 = Rational("90/16")
    print(r1.r)
