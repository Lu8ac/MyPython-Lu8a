# Name: Luz Ochoa
# Program: Array Processing with Functions
# PURPOSE:
print ("Demonstrates how a list (array) can be modified")
print (" using loops, conditions, and separate functions.")
#
# CONCEPTS PRACTICED:
# • Lists (arrays)
# • Functions
# • Passing arguments
# • Returning values
# • Conditional logic
# • Updating list elements
# ==========================================================


# ==========================================================
# MAIN PROGRAM
# ==========================================================
#
# Steps:
# 1. Create array
# 2. Print original values
# 3. Visit each position
# 4. Decide which function to apply
# 5. Replace values
# 6. Print final array
# ==========================================================

def main():

    # Original data
    x = [63, 14, 56, 10, 28]

    print_array(x, 1)

    for ctr in range(5):

        if x[ctr] % 4 == 0:
            x[ctr] = function_a(x[ctr])

        elif x[ctr] < 20:
            x[ctr] = function_b(
                x[ctr],
                ctr
            )

        elif x[ctr] > 20:
            x[ctr] = function_c(
                ctr
            )

    print_array(x, 2)


# ==========================================================
# FUNCTION A
# ==========================================================
#
# Condition:
# Number divisible by 4
#
# Action:
# Divide by 2
#
# Example:
# 56 → 28
# ==========================================================

def function_a(number):

    return number // 2


# ==========================================================
# FUNCTION B
# ==========================================================
#
# Condition:
# Number less than 20
#
# Action:
# Subtract index position
#
# Example:
# value=14
# index=1
#
# 14−1=13
# ==========================================================

def function_b(
        number,
        position
):

    return number - position


# ==========================================================
# FUNCTION C
# ==========================================================
#
# Condition:
# Number greater than 20
#
# Action:
# Replace with:
#
# position + 5
#
# Example:
# position=0
#
# result=5
# ==========================================================

def function_c(
        position
):

    return position + 5


# ==========================================================
# PRINT ARRAY
# ==========================================================
#
# Displays contents.
#
# Example:
#
# x[0]=63
# x[1]=14
# ==========================================================

def print_array(
        values,
        version
):

    print()

    print(f"ARRAY {version}")

    for ctr in range(5):

        print(
            f"x[{ctr}] = "
            f"{values[ctr]}"
        )


# ==========================================================
# PROGRAM START
# ==========================================================

main()
