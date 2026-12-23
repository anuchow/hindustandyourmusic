import mirdata 
saraga = mirdata.initialize("saraga_hindustani", data_home = "data/saraga") #setting up a loader for one dataset
#saraga_hindustani is the dataset's name in mirdata's catalog
#where on the computer the dataset's files will live
print(saraga)
saraga.download(partial_download = ["index"]) #this downloads the index file, which is a small file that contains metadata about the dataset
print(saraga.validate()) #this checks if the file is downloaded