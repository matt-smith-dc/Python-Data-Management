#Program to parse files in directory and log file information


#Constant variables
FILES_PATH = "C:\\Users\\matts\\Datasets"
#DELIMITER = ","
NUM_ROWS_TO_PARSE_CHARS = 5

#Library to perform complex directory functions
import glob

#function to return list of file path and file name of given file
def filePathName(f):
	indexFileName = len(f) - f[::-1].index("\\")
	return [f[0:indexFileName],f[indexFileName:len(f)]]

#Creates and array of the files in the Path, with option to only include specific extensions
# as well as only files in folder or files in folder and all subfolders
def getFilesList(extension=".*", allSubfolders=True):
	if allSubFolders:
		return glob.glob(FILES_PATH + "\\*\\*" + extension) + glob.glob(FILES_PATH + "\\*" + extension)
	else:
		return glob.glob(FILES_PATH + "\\*" + extension)

#Parse top number of rows and parse characters to identify potential qualifiers and delimiters
def readTopRows(f):
    count_rows = 0
    ascii_value_count = {}
    with open(f) as r:
        for l in r:
            for c in l:
                if c in ascii_value_count.keys():
                    ascii_value_count[c] += 1
                else:
                    ascii_value_count[c] = 1 
            count_rows += 1
            if count_rows == NUM_ROWS_TO_PARSE_CHARS:
                break
    return ascii_value_count
        

#files = getFilesList()
#headersDictionary = headers(files)
#count = 1
#for key, value in headersDictionary.items():
#	combineFiles(value, count, key)
#	count += 1
print(readTopRows("C:\\Users\\matts\\OneDrive\\Documents\\Book Recommendations.txt"))
