# When grouping tests inside classes, each test has a unique instance of the
# class to ensure good test isolation

class TestClassDemoInstance:

    value = 0

    def test_one(self):
        assert self.value == 0
        self.value = 1
        assert self.value == 1


    def test_two(self):
        assert self.value == 0
        assert self.value == 1
