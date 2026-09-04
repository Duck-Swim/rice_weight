from torch.utils.data import Dataset
import pandas as pd
from PIL import Image
import os
from torchvision import transforms
import torch.nn as nn
import torch
import matplotlib.pyplot as plt

class RiceDataset(Dataset):
    def __init__(self,csv_path,split='train',transform=None):
        self.df=pd.read_csv(csv_path)
        self.df=self.df[self.df['split']==split]
        self.transform=transform

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]
        path=os.path.join('cropped_rice',row['filename'])
        img=Image.open(path)
        label=self.df.iloc[idx]['label']
        if self.transform:
            img = self.transform(img)

        return img,label


transform=transforms.Compose([transforms.ToTensor(),
                              transforms.Resize((400,360)),
                              transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
                              ])

from torch.utils.data import DataLoader

# 创建训练集和测试集
train_set = RiceDataset('mark.csv', split='train', transform=transform)
test_set = RiceDataset('mark.csv', split='test', transform=transform)

# 包装成 DataLoader
train_loader = DataLoader(train_set, batch_size=16, shuffle=True)
test_loader = DataLoader(test_set, batch_size=5, shuffle=False)

import torchvision.models as models

# 加载 ResNet18 的网络结构 + 预训练权重
model = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)

num_features = model.fc.in_features   # ResNet18 最后全连接层的输入维度是 512
model.fc = nn.Linear(512, 2)   # 改成 2 分类的输出

criterion = nn.CrossEntropyLoss()
optimizer=torch.optim.Adam(model.parameters(),lr=0.0001)

plt.ion()
fig,ax = plt.subplots()
loss_list=[]

for epoch in range(5):
    for img,label in train_loader:
        output=model(img)
        loss=criterion(output,label)
        print(loss.item())

        loss_list.append(loss.item())
        ax.cla()
        ax.plot(loss_list)
        ax.set_title(f'Epoch {epoch} loss {loss.item()}')
        plt.pause(0.1)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()


plt.ioff()
plt.savefig('loss.jpg')
plt.show()

correct=0
model.eval()
with torch.no_grad():
    for img,label in test_loader:
        output=model(img)
        loss=criterion(output,label)
        print(loss.item())
        _,pred=output.max(1)
        print(pred.numpy())
        correct+=(pred == label).sum().item()


print(correct/len(test_set))

torch.save(model.state_dict(), 'rice_model.pth')