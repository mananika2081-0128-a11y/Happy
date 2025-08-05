
# with open("C:/Users/Mananika/CSS/parameter.pty/demo.txt",mode="r")as file:
#     content=file.read()
#     print(content)

import csv
from datetime import date
file__path__= 'C:/Users/Mananika/CSS/parameter.pty/data.csv'
#reading csv file using csv.reader
with open(file__path__, mode='r') as file:
    csv_reader= csv.reader(file)
    header=next(csv_reader)
    for row in csv_reader:
        print(row)

#writing data to csv file using csv.writer

# import csv
# file_path='C:/Users/Mananika/CSS/parameter.pty/data.csv'
# with open(file_path, mode='w', newline='') as file:
#     csv_writer= csv.writer(file)
#     csv_writer.writerow(['Name', 'Age', 'city'])# write heading
#     for row in data:
#      csv_writer.writerow(row)


    


    