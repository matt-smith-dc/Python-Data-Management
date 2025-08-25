#Constant variables
FILES_PATH = "C:\\Users\\matts\\Datasets"
DELIMITER = ","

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

#Create dictionary of all headers in files mapped to list of files with those headers 
#NOTE: Assumes headers are in 1st row
def headers(files):
	headersList = {}
	for f in files:
		with open(f, "r" as i:
			if line in headersList.keys():
				headersList[line].append(f)
			else:
				headersList[line] = [f]
			break
	return headersList

#Combine files with same headers
def combineFiles(files, count, header):
	with open(FILES_PATH + "\\combined_file_" + str(count) + ".txt", "w") as o:
		o.write("FilePath" + DELIMITER + "FileName" + DELIMITER + header)
		for f in files:
			filePathNameArr = filePathName(f)
			path = filePathNameArr[0]
			name = filePathNameArr[1]
			row_num = 1
			with open(f, "r") as i:
				for line in i:
					linePrint = line
					if linePrint[:-1] != "\n":
						linePrint += "\n"
					if row_num > 1:
						o.write(path + DELIMITER + name + DELIMITER + linePrint)
					row_num += 1

files = getFilesList()
headersDictionary = headers(files)
count = 1
for key, value in headersDictionary.items():
	combineFiles(value, count, key)
	count += 1
