# -*- coding: utf-8 -*-
"""
Created on Thu Jul 21 08:35:35 2022

@author: matts
"""


import os
import time

folder_to_read = "C:/Users/matts/Downloads/wid_all_data/"

folder_to_write = "C:/Users/matts/Documents/Economics Resources/WID Cleaned Data/"

set_delimiter = ";"
number_rows_for_update = 100000

#Parse text file to determine character frequency and guess delimiter
def parseTextFile(read_path, read_file, write_path):
    row_count = 0
    out_file = open(write_path + "cleaned_" + read_file, "w", encoding ='ISO-8859-1')
    with open(read_path + read_file, encoding ='ISO-8859-1') as f:
        
        #print(f)
        for line in f:
            if (row_count + 1) % number_rows_for_update == 0:
                print(row_count + 1)
            for c in line:
                if ord(c) == 8220 or ord(c) == 8221:
                    out_file.write('"')
                elif ord(c) == 8211:
                    out_file.write("-")
                else:
                    #print(c + "\t" + str(ord(c)))
                    out_file.write(c)
            row_count += 1
    out_file.close()
            
#Create list of files and their relevant information            
def getFilesInDirectory(folder):
    file_information_array = []
    for root, dirs, files in os.walk(folder):
        if root == folder:
            for name in files:
                new_row = {}
                if root[-1] == "/":
                    new_row["FilePath"] = root
                else:
                    new_row["FilePath"] = root + "/"
                new_row["FileName"] = os.path.splitext(name)[0] + os.path.splitext(name)[1]
                new_row["FileExtension"] = os.path.splitext(name)[1]
                
                file_information_array.append(new_row)
    return file_information_array



start_time = time.time()
file_information_array = getFilesInDirectory(folder_to_read)

for index in range(0, len(file_information_array)):
    file_record = file_information_array[index]
    if (file_record["FileExtension"] != ".txt" or file_record["FileExtension"] != ".csv") :
        file_start_time = time.time()
        parseTextFile(file_record["FilePath"], file_record["FileName"], folder_to_write)
        print(str(time.time() - file_start_time) + "\t" + file_record["FilePath"] + file_record["FileName"])
    else:
        print(file_record["FilePath"] + file_record["FileName"])
print(time.time() - start_time)

