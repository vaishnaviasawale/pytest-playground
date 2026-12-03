# pytest provides Builtin fixtures/function arguments to request arbitrary
# resources, like a unique temporary directory:

def test_needsfile(tmp_path):
    print(tmp_path)
    assert 0


# List the name tmp_path in the test function signature and pytest will lookup
# and call a fixture factory to create the resource before performing the test
# function call. Before the test runs, pytest creates a unique-per-test-
# invocation temporary directory

# The tmp_path fixture will provide a temporary directory unique to each test
# function.

# tmp_path is a pathlib.Path object.

CONTENT = "content"


def test_create_file(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "hello.txt"
    p.write_text(CONTENT, encoding="utf-8")
    assert p.read_text(encoding="utf-8") == CONTENT
    assert len(list(tmp_path.iterdir())) == 1
    assert 0  # Fails because bool(0) is False -> raises an AssertionError

    # Running this would result in a passed test except for the last assert 0
    # line which we use to look at value
    # Suppose you want to investigate what happens after the file is created.
    # You can deliberately put assert 0 at that point.
    # You can run pytest with: pytest --pdb
    # Here's what happens:
    # 1. Pytest executes your test.
    # 2. The directory is created.
    # 3. The file is created and written.
    # 4. The first assertion passes.
    # 5. Python reaches assert 0.
    # 6. An AssertionError occurs.
    # 7. Pytest automatically opens the Python debugger (pdb).
    # Now you're inside the debugger!

    # You can inspect variables:
    # p -> This displays the file path.
    # p.exists() -> Checks whether the file exists.
    # p.read_text() -> Displays the file contents.

    # You can also inspect:
    # tmp_pathd
    # d
    # This lets you investigate the state of your program at the exact point
    # where you deliberately stopped execution.