class Solution:
    def numberToWords(self, num: int) -> str:

        if num == 0:
            return "Zero"

        ones = [
            "", "One", "Two", "Three", "Four", "Five",
            "Six", "Seven", "Eight", "Nine", "Ten",
            "Eleven", "Twelve", "Thirteen", "Fourteen",
            "Fifteen", "Sixteen", "Seventeen", "Eighteen",
            "Nineteen"
        ]

        tens = [
            "", "", "Twenty", "Thirty", "Forty",
            "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"
        ]

        # Convert a number smaller than 1000 into words.
        def convert(n):

            if n == 0:
                return ""

            if n < 20:
                return ones[n]

            if n < 100:
                return tens[n // 10] + (
                    " " + ones[n % 10] if n % 10 else ""
                )

            return ones[n // 100] + " Hundred" + (
                " " + convert(n % 100) if n % 100 else ""
            )

        # Each group of three digits has its own place name.
        groups = ["", "Thousand", "Million", "Billion"]

        result = []
        index = 0

        # Process the number three digits at a time, starting from the right.
        while num > 0:

            group = num % 1000

            if group:
                words = convert(group)

                if groups[index]:
                    words += " " + groups[index]

                result.append(words)

            num //= 1000
            index += 1

        # We processed groups from right to left, so reverse them.
        return " ".join(result[::-1])


# Time Complexity: O(1), because the integer has at most 10 digits
# under the problem constraints, so we process a fixed number of groups.
#
# Space Complexity: O(1), because the lookup lists and result contain
# only a fixed number of entries.