import sys

if len(sys.argv) != 4:
    print("Usage: python sys_sum.py num1 num2 num3")
else:
    nums = list(map(int, sys.argv[1:]))
    print(f"Sum = {sum(nums)}")