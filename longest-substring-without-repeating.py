from functools import reduce
class Solution:
    def length_of_longest_substring(self, s: str) -> int:
        initial_state = (0, 0, {})

        def slide_window(state, current):
            strip_len, strip_start, seen = state
            i, c = current

            # Adjust the sliding window accordingly.
            if c in seen and i >= strip_start:
                new_strip_start = seen[c] + 1
            else:
                new_strip_start = strip_start
            new_strip_len = i - new_strip_start + 1

            # Mark search
            seen[c] = i

            return max(new_strip_len, strip_len), strip_start, seen


        # Pipeline
        # 1. Enumerate : Pairing characters & indices
        # 2. Reduce : Slide window and extract max. substring lengths.
        state_aggregate = reduce(slide_window, enumerate(s), initial_state)
        return state_aggregate[0]


if __name__ == '__main__':
    s = Solution()
    print(s.length_of_longest_substring("abcabcbb"))