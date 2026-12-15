import shutil


with open("val.txt", "r") as file:
  for line in file:
    name_lj = line[0:10]
    shutil.move("ljset-mulaw-splited/{}-feats.npy".format(name_lj), "ljset-mulaw-splited/dev/{}-feats.npy".format(name_lj))
    shutil.move("ljset-mulaw-splited/{}-wave.npy".format(name_lj), "ljset-mulaw-splited/dev/{}-wave.npy".format(name_lj))

with open("test.txt", "r") as file:
  for line in file:
    name_lj = line[0:10]
    shutil.move("ljset-mulaw-splited/{}-feats.npy".format(name_lj), "ljset-mulaw-splited/eval/{}-feats.npy".format(name_lj))
    shutil.move("ljset-mulaw-splited/{}-wave.npy".format(name_lj), "ljset-mulaw-splited/eval/{}-wave.npy".format(name_lj))