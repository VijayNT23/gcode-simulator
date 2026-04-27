from src.parser import parse_line

def test_parse_line():
    cmd, coords = parse_line("G1 X5 Y10")

    assert cmd == "G1"
    assert coords["X"] == 5
    assert coords["Y"] == 10

if __name__ == "__main__":
    test_parse_line()
    print("Test passed!")