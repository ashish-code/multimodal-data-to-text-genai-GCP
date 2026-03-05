
import os
import pandas as pd
import numpy as np
import matplotlib
# import platform
# if platform.system() == 'Monterey':
#     matplotlib.use('MacOSX')
import matplotlib.pyplot as plt
from skimage import io

false_positive_csv_path = './results/negative_images.csv'
sample_image_path = './results/negative_images/'

if not os.path.exists(sample_image_path):
    os.mkdir(sample_image_path)

fp_df = pd.read_csv(false_positive_csv_path, index_col='number')

print(fp_df.head())
print(fp_df.columns)

# fp_df_rnd = fp_df.sample(n=100, random_state=42)

# print(fp_df_rnd.head())

for index, row in fp_df.iterrows():
    appliance_name = row['appliance']
    company_name = row['company']
    product_name = row['product']
    caption = row['caption']
    image_name = row['hash']
    image_path = row['path']

    image = io.imread(image_path)

    result_image_path = sample_image_path + '_'.join([appliance_name,company_name,product_name,image_name]) + '.jpg'


    fig, (ax1, ax2) = plt.subplots(1, 2)
    fig.suptitle(f'appliance name: {appliance_name}')
    ax1.imshow(image)
    ax1.set_title(f'{appliance_name}-{company_name}-{product_name}')
    ax1.axis('off')
    ax2.text(0, 0.5, caption, fontsize=14, wrap=True)
    # ax2.set_title(f'caption set')
    ax2.axis('off')
    # plt.show()
    plt.savefig(result_image_path, format='jpg', dpi=150)
    # plt.close()
    print(result_image_path)
    

