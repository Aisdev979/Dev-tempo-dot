class SetOperations:
    def __init__(self, first_set: list[int], second_set: list[int]) -> None:
        self.first_set = first_set
        self.second_set = second_set

    def get_union(self) -> list[int]:
        """Get the union of both sets."""
        combined_elements = [*self.first_set, *self.second_set]
        return sorted(set(combined_elements))

    def get_intersection(self) -> list[int]:
        """Get values that appear in both sets."""
        in_second = set(self.second_set)
        return [number for number in self.first_set if number in in_second]

    def get_difference(self) -> list[int]:
        """Get values in the first set that are not in the second."""
        in_second = set(self.second_set)
        return [number for number in self.first_set if number not in in_second]

    def get_symmetric_difference(self) -> list[int]:
        """Get values that appear in exactly one of the two sets."""
        in_first = set(self.first_set)
        in_second = set(self.second_set)
        

        not_in_second_set = [n for n in self.first_set if n not in in_second]
        not_in_first_set = [n for n in self.second_set if n not in in_first]

        return sorted([*not_in_second_set, *not_in_first_set])

    def display_sets(self) -> None:
        print("First Set:", self.first_set)
        print("Second Set:", self.second_set)
        print("Union:", self.get_union())
        print("Intersection Set:", self.get_intersection())
        print("Difference Set:", self.get_difference())
        print("Symmetric Difference Set:", self.get_symmetric_difference())


if __name__ == "__main__":
    # Create an instance
    set_calculator = SetOperations(
        [2, 3, 4, 5, 6],
        [1, 2, 3, 4, 8, 9],
    )

    # Display results
    set_calculator.display_sets()