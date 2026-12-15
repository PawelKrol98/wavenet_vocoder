import os
trainfiles = []

with open("train_files.txt", "r") as file:
  for line in file:
    file_id = line.split('/')[2].split('|')[0].split('.')[0]
    trainfiles.append(file_id)
with open('train_ids.txt', 'w') as f:
    for tf in trainfiles:
        f.write("{}\n".format(tf))