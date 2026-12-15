import os
trainfiles = []

with open("train_files.txt", "r") as file:
  for line in file:
    file_id = line.split('/')[2].split('|')[0].split('.')[0]
    trainfiles.append(file_id)
with open('ljset-mulaw-splited/train_no_dev/train.txt', 'w') as f:
    for tf in trainfiles:
        f.write("{}-wave.npy|{}-feats.npy|{}|dummy\n".format(tf, tf, os.path.getsize('ljset-mulaw-splited/train_no_dev/'+tf+'-wave.npy')//1024))