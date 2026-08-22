import os

def file_rename(folder_path,prefix,start_index=1):
    try:
        files = os.listdir(folder_path)
    except FileNotFoundError:
        print("not found,check the folder path")
        return

    for i, filename in enumerate(files):
        if filename.startswith('.'):
            continue

        file_ext = os.path.splitext(filename)[1]

        new_name = f'{prefix}_{start_index+i:03d}{file_ext}'

        old_path = os.path.join(folder_path, filename)
        new_path = os.path.join(folder_path, new_name)

        os.rename(old_path, new_path)
        print(f'{filename} -> {new_name}')

target_folder=r'C:\Users\22984\PyCharmMiscProject\米饭估重模型\raw_rice'
file_rename(target_folder,'rice',start_index=1)