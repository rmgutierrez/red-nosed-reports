def check_grad(nums):
  # check if change is gradual
  for i in range(len(nums)-1):
    if (int(nums[i+1]) - int(nums[i])) not in [1,2,3]:
      return 0
  return 1

def dampener(nums):
  # remove each number from the failed report and rerun the entire algorithm again
  sol = 0
  copy = []

  for num in nums:
    copy = nums.copy()
    copy.remove(num)
    a = sorted(copy)
    b = sorted(copy, reverse=True)
    if copy == a or copy == b:
      if check_grad(a):
        return 1
  return 0

def main():
  filename = 'input.txt'
  sol = 0 # number of initial safe reports
  xtra = 0 # number of extra safe reports after dampening
  hi = []

  with open(filename, 'r') as readfile:
    for readline in readfile:
      nums_str = readline.split()
      nums = [int(item) for item in nums_str] # change num strings into int
      # sort both ascending and descending to compare whether the line is actually sorted
      a = sorted(nums)
      b = sorted(nums, reverse=True)
      if (nums == a or nums == b) and check_grad(a):
        sol += 1
      else:
        # All lines that fail the initial check are put into the dampener
        if dampener(nums):
          xtra += 1
  
  print(sol + xtra)

if __name__ == "__main__":
  main()