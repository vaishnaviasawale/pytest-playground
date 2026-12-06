# pytest allows for grouping assertions within a normal test, known as
# subtests.

# Subtests are an alternative to parametrization, particularly useful when the
# exact parametrization values are not known at collection time.

def test(subtests):
    for i in range(5):
        with subtests.test(msg="custom message", i=i):
            assert i % 2 == 0
