# A or B
# Platform: HackerRank
# Difficulty: Medium
# Topics: Algorithms

change $B'_i$).
- $C_i = 1$:
  - $A'_i = 0, B'_i = 1$: $B'_i$ MUST be 1 because $A'_i | B'_i = 1$. (Cannot change $B'_i$).
  - $A'_i = 1, B'_i = 0$: $B'_i$ is already 0. (Cannot make $B'_i$ smaller).
  - $A'_i = 1, B'_i = 1$: If `rem_k` >= 1, this state would have been converted to $A'_i = 0, B'_i = 1$ during the pass! So this state cannot exist if `rem_k` >= 1.

WOW. That means $B'$ is AUTOMATICALLY minimized once $A'$ is minimized!
That is extremely clean!

Let's double check:
Wait, what if $A'_i = 1, B'_i = 0$ (cost 2 to change $A'_i \to 0, B'_i \to 1$), but we only have 1 flip left.
Could we change $B'_i \to 1$ and $A'_i \to 0$? We need 2 flips for that, but we only have 1 flip left, so we can't.
Could we change something else? No.

Wait! Is there any edge case?
Let's re-verify: