
def greeting():
    print("Hello there!")


def calculate_pi(digits=5):
    """Calculate PI rounded to `digits` decimal places (default 5 -> 3.14159).

    Uses Machin's formula: pi = 16*arctan(1/5) - 4*arctan(1/239),
    computed with integer arithmetic and extra guard digits to avoid
    rounding errors.
    """
    guard = 10
    scale = 10 ** (digits + guard)

    def arctan_inv(x):
        # arctan(1/x) = 1/x - 1/(3x^3) + 1/(5x^5) - ...
        power = scale // x
        total = power
        x_squared = x * x
        n = 1
        sign = 1
        while power:
            power //= x_squared
            n += 2
            sign = -sign
            total += sign * (power // n)
        return total

    pi_scaled = 16 * arctan_inv(5) - 4 * arctan_inv(239)
    rounded = (pi_scaled + 10 ** guard // 2) // 10 ** guard
    return rounded / 10 ** digits


if __name__ == "__main__":
    print(calculate_pi())  # 3.14159

