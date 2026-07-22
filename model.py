# Importing all packages 
import numpy as np
import matplotlib.pyplot as plt
from torch.utils import data
import torch
from torch import nn
from torch import optim
import torchvision
import torch.nn.functional as F
from torchvision import datasets, transforms, models
import torchvision.models as models
from PIL import Image, ImageFile
import json
from torch.optim import lr_scheduler
import random
import os
import sys

print('Imported packages')
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = models.resnet152(pretrained=False)
num_ftrs = model.fc.in_features
out_ftrs = 5
model.fc = nn.Sequential(nn.Linear(num_ftrs, 512),nn.ReLU(),nn.Linear(512,out_ftrs),nn.LogSoftmax(dim=1))
criterion = nn.NLLLoss()
optimizer = torch.optim.Adam(filter(lambda p:p.requires_grad,model.parameters()) , lr = 0.00001)

scheduler = lr_scheduler.StepLR(optimizer, step_size=5, gamma=0.1)
model.to(device);
# to unfreeze more layers


for name,child in model.named_children():
    if name in ['layer2','layer3','layer4','fc']:
        #print(name + 'is unfrozen')
        for param in child.parameters():
            param.requires_grad = True
    else:
        #print(name + 'is frozen')
        for param in child.parameters():
            param.requires_grad = False
optimizer = torch.optim.Adam(filter(lambda p:p.requires_grad,model.parameters()) , lr = 0.000001)
scheduler = lr_scheduler.StepLR(optimizer, step_size=5, gamma=0.1)

def load_model(path):
    checkpoint = torch.load(
        path,
        map_location="cpu",
        weights_only=False
    )
    model.load_state_dict(checkpoint['model_state_dict'])
    optimizer.load_state_dict(checkpoint['optimizer_state_dict'])

    return model
def inference(model, file, transform, classes):
    file = Image.open(file).convert('RGB')
    img = transform(file).unsqueeze(0)
    print('Transforming your image...')
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.eval()
    with torch.no_grad():
        print('Passing your image to the model....')
        out = model(img.to(device))
        ps = torch.exp(out)
        top_p, top_class = ps.topk(1, dim=1)

        value = top_class.item()
        predicted_class = classes[value]

        confidence = top_p.item() * 100

        probabilities = (ps.squeeze() * 100).tolist()

        print("Predicted Severity Value:", value)
        print("Predicted Class:", predicted_class)
        print("Confidence:", round(confidence, 2), "%")

        recommendations = {
            0: "No diabetic retinopathy detected. Continue routine annual eye examinations.",
            1: "Mild diabetic retinopathy detected. Schedule ophthalmology follow-up within 12 months.",
            2: "Moderate diabetic retinopathy detected. Recommend ophthalmology referral within 4 weeks.",
            3: "Severe diabetic retinopathy detected. Urgent ophthalmology consultation recommended.",
            4: "Proliferative diabetic retinopathy detected. Immediate retinal specialist referral is recommended."
        }

        recommendation = recommendations[value]

        return value, predicted_class, confidence, probabilities, recommendation
        # plt.imshow(np.array(file))
        # plt.show()


MODEL_PATH = os.path.join(os.path.dirname(__file__), "classifier.pt")
model = load_model(MODEL_PATH)
print("Model loaded Succesfully")
classes = ['No DR', 'Mild', 'Moderate', 'Severe', 'Proliferative DR']
test_transforms = torchvision.transforms.Compose([
    torchvision.transforms.Resize((224, 224)),
    torchvision.transforms.ToTensor(),
    torchvision.transforms.Normalize(
        mean=(0.485, 0.456, 0.406),
        std=(0.229, 0.224, 0.225)
    )
])
def main(path):

    value, predicted_class, confidence, probabilities, recommendation = inference(
        model,
        path,
        test_transforms,
        classes
    )

    return (
        value,
        predicted_class,
        confidence,
        probabilities,
        recommendation
    )

