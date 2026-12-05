import unittest

from hypothesis import given, strategies as st

from hiker import answer


class TestHiker(unittest.TestCase):

    @given(st.integers(min_value=2, max_value=36))
    def test_answer_reads_back_as_42_in_every_base(self, base: int) -> None:
        self.assertEqual(42, int(answer(base), base))


if __name__ == '__main__':
    unittest.main()  # pragma: no cover
