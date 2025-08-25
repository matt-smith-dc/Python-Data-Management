
#Python script to process data

#Files Dataframe
#--------------------
#FileID
#FilePath
#FileName
#FileExtension
#FileSizeBytes
#Readable
#ExcelSheetID
#ExcelSheetName
#NumberRows
#NumberColumns
#NumberDuplicateRows
#
#
#Columns Dataframe
#----------------------
#FileID
#FileName
#ExcelSheetID
#ExcelSheetName
#ColumnID
#ColumnName
#DataType
#NumberNonNullValues
#MinValue
#MaxValue
#MaxStringLength
#NumberSpecialCharacters
#NumberUniqueValues



import os
import time
import pandas
import numpy as np
import pandas as pd

pd.set_option('display.max_rows', 500)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 150)

##############################################################################
#####Global variables to be reviewed prior to running script

#Folder of relevant file(s)
folder_to_analyse = "C:/Users/matts/Downloads/wid_all_data/"

#File name, if analysing one specific file
file_to_analyse = ""

#Variables to specify if all subfolders should be analysed or not
read_subfolders = True

#Variables to determine if program should open files or not
open_files = True
readable_file_types = [".txt", ".xlsx", ".xls", ".csv", ".tsv"]

#Variables to specify if script should analyse all lines in a script, or a specific number
review_all_lines = True
number_of_lines_to_review = 5

#Path to save log file
log_file_path = "C:/Users/matts/Documents/Economics Resources/WID_log_folder/"

#Column names for dataframes
file_df_headers = ["FileID", "FilePath", "FileName", "FileExtension", "FileSizeBytes", "Readable", "ExcelSheetID", "ExcelSheetName", "NumberRows", "NumberColumns", "NumberDuplicateRows"]

column_df_headers = ["FileID", "FileName", "ExcelSheetID", "ExcelSheetName", "ColumnID", "ColumnName", "DataType", "NumberNonNullValues", "MinValue", "MaxValue", "MaxStringLength", "NumberSpecialCharacters", "NumberUniqueValues"]

#List of decimal codes for non-ASCII characters
non_ascii_ords = [0,1,2,3,4,5,6,7,8,11,12,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,127]

#Listed delimiter, right now assuming one delimiter for entire group of files
set_delimiter = ";"

####    Note: setting 'sep = None' allows the pandas parser to make an educated guess about the delimiter

#Number of rows to update command line to show progress to user when running parseTextFile function
number_rows_for_update = 100000

parse_txt_files = False

############################################################################################################
############### Functions

#Create an array of information about columns from dataframe
def columnInformationArray(file_index, file_name, sheet_index, sheet_name, df):
    specific_columns_df = pd.DataFrame(columns = column_df_headers)
    for column in df:
        new_row = {}
        new_row["FileID"] = [file_index]
        new_row["FileName"] = [file_name]
        new_row["ExcelSheetID"] = [sheet_index]
        new_row["ExcelSheetName"] = [sheet_name]
        new_row["ColumnID"] = [df.columns.get_loc(column)]
        new_row["ColumnName"] = [column]
        new_row["DataType"] = [df[column].dtypes]
        new_row["NumberNonNullValues"] = [df[column].count()]
        max_string_length = np.NaN
        if df[column].dtypes == "object":
            max_string_length = df[column].map(str).map(len).max()
            min_val = df[column].map(str).dropna().min()
            max_val = df[column].map(str).dropna().max()
            number_unreadable_characters = df[column].map(str).apply(lambda x: len(''.join([i if ord(i) in non_ascii_ords else '' for i in x]))).sum()
        else:
            min_val = df[column].dropna().min()
            max_val = df[column].dropna().max()
            number_unreadable_characters = np.NaN
        new_row["MinValue"] = [min_val]
        new_row["MaxValue"] = [max_val]
        new_row["MaxStringLength"] = [max_string_length]
        new_row["NumberSpecialCharacters"] = [number_unreadable_characters]
        new_row["NumberUniqueValues"] = [df[column].nunique()]
        specific_columns_df = pd.concat([specific_columns_df, pd.DataFrame.from_dict(new_row)])
    return specific_columns_df

#Read Excel files and create dataframes of data using Pandas
def readExcelFile(file_index, file_record):
    specific_file_df = pd.DataFrame(columns = file_df_headers)
    specific_columns_df = pd.DataFrame(columns = column_df_headers)
    file_name = file_record["FileName"][0]
    file = file_record["FilePath"][0] + file_name + file_record["FileExtension"][0]
    sample_rows = {}
    df_excel_dict = pd.read_excel(file, sheet_name=None)
    sheet_names = list(df_excel_dict.keys())
    for key_index in range(len(sheet_names)):
        complete_file_record = file_record.copy()
        key = sheet_names[key_index]
        df = df_excel_dict[key]
        complete_file_record["ExcelSheetID"] = [key_index]
        complete_file_record["ExcelSheetName"] = [key]
        complete_file_record["NumberRows"] = [df.shape[0]]
        complete_file_record["NumberColumns"] = [df.shape[1]]
        complete_file_record["NumberDuplicateRows"] = [df.duplicated().sum()]
        complete_file_record["FileID"] = [file_index]
        specific_file_df = pd.concat([specific_file_df, pd.DataFrame.from_dict(complete_file_record)])
        columns_df = columnInformationArray(file_index, file_name, key_index, key, df)
        specific_columns_df = pd.concat([specific_columns_df, columns_df])
        sample_rows[file + " - " + key] = df.head(number_of_lines_to_review)
    return specific_file_df, specific_columns_df, sample_rows

#Read Excel files and create dataframes of data using Pandas
def readTextFile(file_index, file_record):
    specific_file_df = pd.DataFrame(columns = file_df_headers)
    file_name = file_record["FileName"][0]
    file = file_record["FilePath"][0] + file_name + file_record["FileExtension"][0]
    complete_file_record = file_record.copy()
    sample_rows = {}
    if set_delimiter != "":
        df = pd.read_csv(file, sep = set_delimiter, index_col = False, encoding='ISO-8859-1')
    else:
        df = pd.read_csv(file, index_col = False)

    complete_file_record["ExcelSheetID"] = [np.NaN]
    complete_file_record["ExcelSheetName"] = [np.NaN]
    complete_file_record["NumberRows"] = [df.shape[0]]
    complete_file_record["NumberColumns"] = [df.shape[1]]
    complete_file_record["NumberDuplicateRows"] = [df.duplicated().sum()]
    complete_file_record["FileID"] = [file_index]
    specific_file_df = pd.concat([specific_file_df, pd.DataFrame.from_dict(complete_file_record)])
    sample_rows[file] = df.head(number_of_lines_to_review)
    specific_columns_df = columnInformationArray(file_index, file_name, np.NaN, np.NaN, df)
    return specific_file_df, specific_columns_df, sample_rows
    
#Parse text file to determine character frequency and guess delimiter
def parseTextFile(file):
    character_dictionary = {}
    row_count = 0
    number_columns_by_delimiter = {}
    blank_rows = []
    blank_row_indicators = ["\r\n", "\n"]
    with open(file, newline="", encoding='ISO-8859-1') as f:
        #print(f)
        for line in f:
            #print("'" + line + "'")
            if line in blank_row_indicators:
                blank_rows.append(row_count + 1)
            if row_count > number_of_lines_to_review and review_all_lines == False:
                break
            else:
                if (row_count + 1) % number_rows_for_update == 0:
                    print(row_count + 1)
                for c in line:
                    if c in character_dictionary.keys():
                        character_dictionary[c] += 1
                    else:
                        character_dictionary[c] = 1
                if set_delimiter != "":
                    num_columns_split = len(line.split(set_delimiter))
                    if num_columns_split in number_columns_by_delimiter.keys():
                        number_columns_by_delimiter[num_columns_split][0] += 1
                        number_columns_by_delimiter[num_columns_split][1].append(row_count + 1)
                    else:
                        number_columns_by_delimiter[num_columns_split] = [1, [row_count + 1]]
            row_count += 1
    max_appearances = [keys for keys, values in character_dictionary.items() if values == max(character_dictionary.values())]
    sorted_char_dictionary = {key: value for key, value in sorted(character_dictionary.items(), key = lambda x: x[1], reverse = True)}
    return row_count, sorted_char_dictionary, max_appearances, number_columns_by_delimiter

            
#Create list of files and their relevant information            
def getFilesInDirectory(folder):
    file_information_array = []
    for root, dirs, files in os.walk(folder):
        if root == folder or read_subfolders:
            for name in files:
                new_row = {}
                if root[-1] == "/":
                    new_row["FilePath"] = [root]
                else:
                    new_row["FilePath"] = [root + "/"]
                new_row["FileName"] = [os.path.splitext(name)[0]] 
                new_row["FileExtension"] = [os.path.splitext(name)[1]]
                new_row["FileSizeBytes"] = [os.stat(os.path.join(root, name)).st_size]
                if os.path.splitext(name)[1] in readable_file_types:
                    new_row["Readable"] = [True]
                else:
                    new_row["Readable"] = [False]
                file_information_array.append(new_row)
    return file_information_array
                
#Merge dictionaries together (Assumes they don't have overlapping keys)
def mergeDictionaries(x, y):
    new_dict = x.copy()
    new_dict.update(y)
    return new_dict

##########################################################################################################
#######################Running portion of script

#Used to measure how long it takes to run, useful to scope length of time for a subset
start_time = time.time()

file_information_df = pd.DataFrame(columns = file_df_headers)
column_information_df = pd.DataFrame(columns = column_df_headers)
sample_data_dictionary = {}     #Keys: [FileID, ExcelSheetID]; Values: data_df.head()

#Log or describe actions in program
program_action = -1
if file_to_analyse == "":
    file_information_array = getFilesInDirectory(folder_to_analyse)
elif file_to_analyse != "":
    file_information_array = []
    new_row = {}
    new_row["FilePath"] = [folder_to_analyse]
    new_row["FileName"] = [os.path.splitext(folder_to_analyse + file_to_analyse)[0]] 
    new_row["FileExtension"] = [os.path.splitext(folder_to_analyse + file_to_analyse)[1]]
    new_row["FileSizeBytes"] = [os.stat(folder_to_analyse + file_to_analyse).st_size]
    if os.path.splitext(folder_to_analyse + file_to_analyse)[1] in readable_file_types:
        new_row["Readable"] = [True]
    else:
        new_row["Readable"] = [False]
    file_information_df.append(new_row, ignore_index = True)
else:
    print("Error: variables not inputted correctly. Check the 'file_to_analyse', 'read_subfolders', and 'folder_to_analyse' variables")
    print("Press any key to exit")
    input()
    quit()
    
file_indices = file_information_df["FileID"].to_numpy().flatten()
number_files = file_information_df["FileID"].dropna().max()

#Read and analyse files, if supposed to
for index in range(0, len(file_information_array)):
    file_record = file_information_array[index]
    file_str = file_record["FilePath"][0] + file_record["FileName"][0] + file_record["FileExtension"][0]
    if open_files and file_record["Readable"][0] == True:
        print(file_str)
        if file_record["FileExtension"][0] == ".xlsx" or file_record["FileExtension"][0] == ".xls":
            specific_file_df, specific_columns_df, file_sample_data = readExcelFile(index, file_record)
            file_information_df = pd.concat(([file_information_df, specific_file_df]))
            column_information_df = pd.concat(([column_information_df, specific_columns_df]))
            sample_data_dictionary = mergeDictionaries(sample_data_dictionary, file_sample_data)
        else:
            if parse_txt_files:
                row_count, sorted_char_dictionary, max_appearances, number_columns_by_delimiter = parseTextFile(file_str)
                print("# Cols\t# Rows\tMin Row #\tMax Row #")
                for key, value in number_columns_by_delimiter.items():
                    print(str(key) + "\t" + str(value[0]) + "\t" + str(min(value[1])) + "\t" + str(max(value[1])))
                
                print("Char\tOrder\t# Appearances")
                for key, value in sorted_char_dictionary.items():
                    print(key + "\t" + str(ord(key)) + "\t" + str(sorted_char_dictionary[key]))
            
            specific_file_df, specific_columns_df, file_sample_data = readTextFile(index, file_record)
            file_information_df = pd.concat(([file_information_df, specific_file_df]))
            column_information_df = pd.concat(([column_information_df, specific_columns_df]))
            sample_data_dictionary = mergeDictionaries(sample_data_dictionary, file_sample_data)
    else:
        file_record["FileID"] = [index]
        file_information_df = pd.concat([file_information_df, pd.DataFrame.from_dict(file_record)])
        
file_information_df = file_information_df.sort_values(by=["FileID"])

file_information_df.to_csv(log_file_path + "file_df.txt", sep="\t", index=False)
column_information_df.to_csv(log_file_path + "column_df.txt", sep="\t", index=False)

#Output file used to log information
log_file = open(log_file_path + "log_file.txt", "w", encoding='ISO-8859-1')
for key in sample_data_dictionary:
    log_file.write("\n\n" + key + ":" + "\n")
    log_file.write(sample_data_dictionary[key].to_string())
log_file.close()

print(time.time() - start_time)
