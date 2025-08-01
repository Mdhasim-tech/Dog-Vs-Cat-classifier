from tensorflow.keras.preprocessing.image import ImageDataGenerator,img_to_array,load_img
import os

# Define image augmenter
datagen=ImageDataGenerator(
    rescale=1./255,
    rotation_range=40,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

def augment_and_save(img_path,save_dir,prefix):
    img=load_img(img_path)
    x=img_to_array(img)
    x=x.reshape((1,)+x.shape)

    i=0
    for batch in datagen.flow(x,batch_size=1,save_to_dir=save_dir,save_prefix=prefix,save_format='jpeg'):
        i+=1
        if i>30:  # generate 20 images
            break

# 🔁 Loop through all images in directory
input_dir = 'original_images'
for item in os.listdir(input_dir):
    if item.lower().startswith('cat'):
        augment_and_save(os.path.join(input_dir, item), 'augmented_data/cats', 'cat')
    elif item.lower().startswith('dog'):
        augment_and_save(os.path.join(input_dir, item), 'augmented_data/dogs', 'dog')

