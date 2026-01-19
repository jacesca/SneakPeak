def create_adder_method(num, constant):
    """Returns a function that adds `num` to `constant`."""
    return lambda self: num + constant


class DynamicAdder:
    constant = 5  # You can modify this constant if needed


# Define the numbers and dynamically attach methods
for num in [2, 8, 10]:
    setattr(DynamicAdder, f"add_{num}", create_adder_method(num, DynamicAdder.constant))   # noqa


if __name__ == "__main__":
    # Example usage:
    adder = DynamicAdder()

    print(adder.add_2())   # 7
    print(adder.add_8())   # 13
    print(adder.add_10())  # 15
