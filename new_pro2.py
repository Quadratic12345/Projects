import numpy as np
from collections import Counter
import random
def dataset(iris):
    data=[]
    labels=[]
    with open(iris,'r') as file:
        for line in file:
            if line.strip()=="":
                continue
            parts =line.strip().split(',')
            features=list(map(float,parts[:4]))
            label=parts[4]
            data.append(features)
            labels.append(label)
    return np.array(data),np.array(labels)
def train(x,y,test_size=0.2):
    idx=list(range(len(x)))
    random.shuffle(idx)
    s_idx=int(len(x)*(1-test_size))
    t_idx=idx[:s_idx]
    test_idx=idx[s_idx:]
    return x[t_idx],x[test_idx],y[t_idx],y[test_idx]
def distance(x1,x2):
    return np.sqrt(np.sum((x1-x2)**2))
def predict(x_train,y_train,a,k=3):
    distances=[]
    for j in range(len(x_train)):
        dist=distance(a,x_train[i])
        distances.append((dist,y_train[i]))
    distances.sort(key=lambda x: x[0])
    k_n=[label for(_,label) in distances[:k]]
    most_c=Counter(k_n).most_c(1)
    return most_c[0][0]
def prediction(x_train,y_train,x_test,k=3):
    predictions=[]
    for x in x_test:
        prediction.append(predict(x_train,y_train,a,k))
    return np.array(predictions)
def accuracy(y_true,y_pred):
    return np.sum(y_true==y_pred)/len(y_true)
x,y=dataset('iris.data')
x_train,x_test,y_train,y_test=train(x,y)
y_pred=prediction(x_train,y_train,x_test,k=3)
print("The accuracy of the model is: ",accuracy(y_test,y_pred))
print("Flower requirement: ")
sepallength=float(input("Enter sepal length: "))
sepalwidth=float(input('Enter sepal width: '))
petallength=float(input("Enter petal length: "))
petalwidth=float(input("Enter petal width: "))
input_sample=np.array([sepallength,sepalwidth,petallength,petalwidth])
predicting=predict(x_train,y_train,input_sample,k=3)
print("The predicted flower type is: ",predicting)