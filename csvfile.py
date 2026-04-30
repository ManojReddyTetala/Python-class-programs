import csv
with open("filebook.csv" , "w" , newline="") as file :
  writer = csv.writer(file)
  writer.writerow(["Name","Age","City"])
  writer.writerow(["Manoj","18","Mumbai"])
  writer.writerow(["Sai","17","Delhi"])
