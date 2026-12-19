def probability_all_sixes(rolls):
    if rolls < 1:
        return 0.0
    return (1 / 6) ** rolls

try:
    num_rolls = int(input("Enter the number of times the die is rolled: "))

    if num_rolls < 1:
        print("Please enter a positive integer (1 or greater).")
    else:
        S1 = probability_all_sixes(num_rolls)
        percentage = S1 * 100

        print("\nProbability as a fraction: 1 / {6**num_rolls}")
        print("Probability as a decimal:  {prob:.8f}")
        print("Probability as percentage: {percentage:.6f}%")

except ValueError:
    print("Invalid input. Please enter a whole number.")
