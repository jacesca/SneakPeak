from sampleLib import SampleLib


class Sample:
    k = 1

    def print_me(self):
        print('me')


print(Sample.k)
Sample().print_me()
print(Sample().__dir__())

print(SampleLib.__name__)
