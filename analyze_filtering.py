
import pandas as pd
import os
import matplotlib.pyplot as plt

false_positive_csv_path = './results/false_positives.csv'
positive_csv_path = './results/positives.csv'
all_images_csv_path = './results/all_images.csv'


false_df = pd.read_csv(false_positive_csv_path, index_col='number')
positive_df = pd.read_csv(positive_csv_path, index_col='number')
all_images_df = pd.read_csv(all_images_csv_path, index_col='number')



print(all_images_df['appliance'].value_counts())
print(false_df['appliance'].value_counts())