import os
import shutil

os.makedirs('train_data', exist_ok=True)
os.makedirs('test_data', exist_ok=True)

with open('./mark.txt') as f:
    for line in f.readlines():
        con=line.split(' ')
        filename=con[0]
        source_dir=os.path.join('cropped_rice',filename)

        if len(con) == 2:
            dest_dir=os.path.join('train_data',filename)
            shutil.move(source_dir,dest_dir)
            print(f'{filename}移动到训练集')
        else:
            dest_dir=os.path.join('test_data',filename)
            shutil.move(source_dir,dest_dir)
            print(f'{filename}移动到测试集')


