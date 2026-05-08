import sys

current_year = None
temp_sum = 0
count = 0

hottest_year = None
highest_avg = -999

for line in sys.stdin:

    line = line.strip()

    year, temp = line.split("\t")

    temp = float(temp)

    if current_year == year:

        temp_sum += temp
        count += 1

    else:

        if current_year:

            avg = temp_sum / count

            print(current_year, "Average Temp =", avg)

            if avg > highest_avg:

                highest_avg = avg
                hottest_year = current_year

        current_year = year
        temp_sum = temp
        count = 1

# Last year calculation
if current_year:

    avg = temp_sum / count

    print(current_year, "Average Temp =", avg)

    if avg > highest_avg:

        highest_avg = avg
        hottest_year = current_year

print("\nHottest Year:", hottest_year)
print("Highest Average Temperature:", highest_avg)