def check_grad(nums):
  # check if change is gradual
  for i in range(len(nums)-1):
    if (int(nums[i+1]) - int(nums[i])) not in [1,2,3]:
      return 0
  return 1

def main():
  filename = 'input.txt'
  sol = 0
  with open(filename, 'r') as readfile:
    for readline in readfile:
      nums_str = readline.split()
      nums = [int(item) for item in nums_str] # change num strings into int
      # sort both ascending and descending to compare whether the line is actually sorted
      a = sorted(nums)
      b = sorted(nums, reverse=True)
      if nums == a or nums == b:
        sol += check_grad(a)
  
  print(sol)

if __name__ == "__main__":
  main()