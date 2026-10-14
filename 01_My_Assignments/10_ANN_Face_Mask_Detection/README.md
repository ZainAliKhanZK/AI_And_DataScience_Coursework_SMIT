# 😷 Binary Image Classification using ANN: Face Mask Detection

A Deep Learning course assignment that builds an **Artificial Neural Network (ANN)** to classify face images as **With Mask** or **Without Mask**. The full workflow is in one Google Colab notebook: data download, splitting, preprocessing, training, evaluation, graphs and prediction on a new image.

## Task

Build an ANN for binary image classification and use it to predict whether a new image shows a person **with a mask** or **without a mask**.

## Dataset

[Face Mask Dataset: With Mask / Without Mask](https://www.kaggle.com/datasets/belsonraja/face-mask-dataset-with-and-without-mask) on Kaggle.

The data is split with the `splitfolders` library:

| Set | Share |
|---|---|
| Train | 70% |
| Validation | 20% |
| Test | 10% |

## Workflow

1. Download the dataset from Kaggle with `kagglehub`
2. Split the data into train, validation and test sets (`splitfolders`)
3. Load the images and resize them to 64 x 64
4. Normalize the pixels (0 to 255 becomes 0 to 1) with a `Rescaling` layer
5. Build and compile the ANN
6. Train the model with validation data
7. Evaluate the model on the test data
8. Plot the training and validation accuracy and loss graphs
9. Predict a new image and show **With Mask** or **Without Mask**

## Model Architecture

```
Input (64 x 64 x 3)
→ Rescaling (1/255)
→ Flatten
→ Dense (256, ReLU)
→ Dense (128, ReLU)
→ Dense (64, ReLU)
→ Dense (1, Sigmoid)
```

| Item | Details |
|---|---|
| Type | ANN (fully connected layers only, no convolution) |
| Loss | Binary cross-entropy |
| Optimizer | Adam |
| Batch size | 32 |
| Epochs | 20 |

The sigmoid output is a number between 0 and 1. A value below 0.5 means **With Mask**, and 0.5 or above means **Without Mask**.

## Results

| Metric | Value |
|---|---|
| Training accuracy (epoch 20) | about 96.2% |
| Validation accuracy (epoch 20) | about 94.0% |
| Test accuracy | [add your test accuracy here] |

The accuracy and loss graphs are in the notebook (Step 11).

## How to Run

1. Open [Google Colab](https://colab.research.google.com).
2. Choose **File → Upload notebook** and select `Face_Mask_ANN_Assignment.ipynb`.
3. Run the cells from top to bottom.
4. In the last step, upload any face image to see the prediction.

## Tech Stack

- Python
- TensorFlow / Keras
- Matplotlib
- Gradio (interactive demo)
- split-folders, kagglehub

## Limitations

- An ANN reads raw pixels and has no sense of shapes, so it works best on images that look like the training images (close, centered faces).
- It can sometimes mistake a beard or other lower-face coverings for a mask.
- A CNN or a pretrained model would give better and more reliable results on photos taken in real conditions.

## Project Structure

```
.
├── Face_Mask_ANN_Assignment.ipynb   # Complete notebook
└── README.md
```

## Author

**Zain Ali Khan**
AI student at SMIU, Karachi
GitHub: [ZainAliKhanZK](https://github.com/ZainAliKhanZK)
