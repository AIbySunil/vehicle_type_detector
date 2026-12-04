# Vehicle Type Detection

This project focuses on detecting and classifying different types of vehicles using a custom-trained YOLO26n model. The model was trained on the UVH-26 dataset.

## Technologies Used

Python  
Ultralytics  
YOLO26  
PyTorch  
OpenCV  
NumPy  

## Dataset

UVH-26 Dataset
link : https://huggingface.co/datasets/iisc-aim/UVH-26

The dataset contains 14 vehicle categories.

## Project Workflow

1. Dataset preparation and preprocessing.
2. Training a YOLO26n model.
3. Saving the trained model weights.
4. Performing inference on images and videos.
5. Saving detection results with bounding boxes and class labels.

## Model Information

Model: YOLO26n  
Image Size: 640 × 640  
Epochs: 30  
Batch Size: 64  
Number of Classes: 14  

## Running the Project

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the prediction script:

```bash
python predict.py
```

Update the input source path in `predict.py` before running inference.

## Sample Outputs

Example vehicle detection results are available in the `sample_outputs` directory.
