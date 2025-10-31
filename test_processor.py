from hypothesis import given, strategies as st
from processor import sanitize_string, parse_int_list, reverse_words
import pytest # It's good practice to import pytest, though not strictly needed here

# The @given decorator will run this test many times with different inputs
@given(st.text() | st.none())
def test_sanitize_string_no_crash(s):
    """Tests that sanitize_string() does not crash on any string or None input."""
    try:
        sanitize_string(s)
    except Exception as e:
        # If any exception occurs, fail the test and show the error
        pytest.fail(f"sanitize_string crashed with: {e} on input {repr(s)}")

@given(st.text() | st.none())
def test_parse_int_list_safe(s):
    """Tests that parse_int_list() does not crash on any string or None input."""
    try:
        parse_int_list(s)
    except Exception as e:
        pytest.fail(f"parse_int_list crashed with: {e} on input {repr(s)}")

@given(st.text() | st.none())
def test_reverse_words_safe(s):
    """Tests that reverse_words() does not crash on any string or None input."""
    try:
        reverse_words(s)
    except Exception as e:
        pytest.fail(f"reverse_words crashed with: {e} on input {repr(s)}")