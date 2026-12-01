import utf


def test_package_exposes_version() -> None:
    assert utf.__version__ == "0.1.0"
