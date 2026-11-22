class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits)):
            digits[i] = str(digits[i])

        digits_string = "".join(digits)

        digits_int = int(digits_string)
        digits_int += 1
        digits_string_out = str(digits_int)
        list_of_digits_string_out = list(digits_string_out)
        for j in range(len(list_of_digits_string_out)):
            list_of_digits_string_out[j] = int(list_of_digits_string_out[j])
        return list_of_digits_string_out
