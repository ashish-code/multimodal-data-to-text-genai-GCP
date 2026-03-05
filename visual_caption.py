# generate a file containing visual captions for every images in a dataset
# generate a csv file containing path to the images and label (label is 1 if appliance name in the caption string otherwise 0)

image_dir = os.environ.get('IMAGE_DIR', 'data/images/')
caption_dir = os.environ.get('CAPTION_DIR', 'data/captions/')

image_caption_label_file_path = os.environ.get('OUTPUT_FILE', 'results/image_caption_label.txt')


import os
import glob

# --------------------------------------------------------------------
PROJECT_ID = os.environ.get('GCP_PROJECT_ID', 'your-gcp-project-id') # @param {type:"string"}
LOCATION = os.environ.get('GCP_LOCATION', 'us-central1')  # @param {type:"string"}

import vertexai
from vertexai.vision_models import ImageTextModel, Image


vertexai.init(project=PROJECT_ID, location=LOCATION)
model = ImageTextModel.from_pretrained("imagetext@001")
# --------------------------------------------------------------------

appliance_name_list = glob.glob(image_dir + '*', recursive=False)
appliance_name_list = [item.split('/')[-1].lower() for item in appliance_name_list]
print(appliance_name_list)

image_list = glob.glob(''.join((image_dir,'**/*.jpg')), recursive=True)

n_images = len(image_list)

img_path_list = []
label_list = []
caption_list = []



# DEBUG_COUNT = 5
error_count = 0

for image_count, image_path in enumerate(image_list):
    # if image_count > DEBUG_COUNT:
    #     break
    appliance_name = image_path.split('/')[5]
    appliance_name = appliance_name.lower()
    caption_file_path = caption_dir + '/'.join(image_path.split('/')[5:-1]) + '/' + image_path.split('/')[-1].split('.')[0]+'.txt'

    if not os.path.exists(caption_file_path):

        try:
            source_image = Image.load_from_file(image_path)
            image_captions_list = model.get_captions(image=source_image, number_of_results=3, language="en")
        except Exception as err:
            print(err)
            error_count += 1
            continue

        image_caption_string = []
        for caption_sentence in image_captions_list:
            for word in caption_sentence.split(' '):
                image_caption_string.append(word.lower())
        image_caption_string = ' '.join(image_caption_string)
        
        # write the image's captions to file
        with open(caption_file_path, 'w') as f:
            f.write(image_caption_string)
            print(f'{image_count}: {caption_file_path} done!')
    
    else:
        print(f'{image_count}: {caption_file_path} already exists, skipping API call')
        with open(caption_file_path, 'r') as f:
            image_caption_string = f.readline()


    if appliance_name in image_caption_string:
        image_label = 1
    else:
        image_label = 0
    # print(f'\n{appliance_name}, {image_caption_string}\n')
    img_path_list.append(image_path)
    label_list.append(image_label)
    caption_list.append(image_caption_string)

n_out_images = len(img_path_list)
with open(image_caption_label_file_path, 'w') as f:
    for i in range(n_out_images):
        outtext = ','.join((img_path_list[i], caption_list[i], str(label_list[i])))
        print(outtext)
        f.writelines(outtext)

print(f'Total errors: {error_count}')
    
    
    

    







