import mirdata 
saraga = mirdata.initialize("saraga_hindustani", data_home = "data/saraga") #setting up a loader for one dataset
#saraga_hindustani is the dataset's name in mirdata's catalog
#where on the computer the dataset's files will live
print(saraga)
#saraga.download(partial_download = ["index"]) #this downloads the index file, which is a small file that contains metadata about the dataset
#print(saraga.validate()) #this checks if the file is downloaded

saraga_ids = saraga.track_ids #gets list of all track ids in the dataset
print(len(saraga_ids))

track1 = saraga.track(saraga_ids[0]) #gets the first track in the dataset
print(track1.metadata) #prints the metadata for the track

from collections import Counter

raga_counts = Counter() #an empty counter, counts the number of occurrences of each rag in the dataset
multi_raga_tracks = 0

for track_id in saraga_ids:
    track = saraga.track(track_id)
    raags = track.metadata["raags"]
    if len(raags) > 1:
        multi_raga_tracks += 1
    for r in raags:
        raga_counts[r["name"]] += 1

print("distinct ragas:", len(raga_counts))
print("top 10:", raga_counts.most_common(10))
print("tracks with more than one raga:", multi_raga_tracks)