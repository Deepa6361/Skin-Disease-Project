import os
import shutil
from sklearn.model_selection import train_test_split

# 1. Define where the organized data is and where the split data will go
source_dir = 'organized_data'
base_dir = 'final_data'
train_dir = os.path.join(base_dir, 'train')
test_dir = os.path.join(base_dir, 'test')

# 2. Get the list of disease categories (folders we just made)
categories = os.listdir(source_dir)

for category in categories:
    cat_path = os.path.join(source_dir, category)
    images = os.listdir(cat_path)
    
    # Split the images for this category
    train_imgs, test_imgs = train_test_split(images, test_size=0.2, random_state=42)
    
    # Create the new train and test folders for this disease
    os.makedirs(os.path.join(train_dir, category), exist_ok=True)
    os.makedirs(os.path.join(test_dir, category), exist_ok=True)
    
    # Move the files
    for img in train_imgs:
        shutil.copy(os.path.join(cat_path, img), os.path.join(train_dir, category, img))
    for img in test_imgs:
        shutil.copy(os.path.join(cat_path, img), os.path.join(test_dir, category, img))

print("✅ Milestone 1 Officially Complete!")
print(f"Data is split and ready in the '{base_dir}' folder.")