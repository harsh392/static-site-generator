import os , shutil

def copy_static(src, dst):

    if os.path.exists(dst):
        shutil.rmtree(dst)
    
    os.mkdir(dst)
    
    for item in os.listdir(src):
        item_dir = os.path.join(src, item)
        if os.path.isfile(item_dir):
            shutil.copy(item_dir, dst)
        else:
            dst_dir = os.path.join(dst, item)
            copy_static(item_dir, dst_dir)
