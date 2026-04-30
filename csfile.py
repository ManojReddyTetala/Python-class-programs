import csv
with open("book12.csv" , "w" , newline="") as file :
  writer = csv.writer(file)
  writer.writerow(["Name","Age","City"])
  writer.writerow(["Manoj","18","Mumbai"])
  writer.writerow(["Reddy","17","Delhi"])
