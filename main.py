'''
In this file we are going to train SLR on Salary data
'''
import numpy as np
import pandas as pd
import  pickle
import sklearn
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score,root_mean_squared_error
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings("ignore")
import os
import sys
class SLR:
    def __init__(self , path):
        try:
            self.path = path
            self.df = pd.read_csv(self.path)
            self.X = self.df[["YearsExperience"]]
            self.y = self.df["Salary"]
            self.X_train,self.X_test,self.y_train,self.y_test = train_test_split(self.X,self.y,test_size=0.2,random_state=42)
        except Exception as e:
            err_ty,er_msg,er_line = sys.exc_info()
            print(f"Error from line no : {er_line.tb_lineno} due to {err_ty} reason was : {er_msg}")
    def training(self):
        try:
            self.reg = LinearRegression()
            self.reg.fit(self.X_train,self.y_train)
            with open("SLR_MODEL.pkl", "wb") as f:
                pickle.dump(self.reg, f)
            print(f"Train Accuracy : {r2_score(self.y_train,self.reg.predict(self.X_train))}")
            print(f"Train Loss : {root_mean_squared_error(self.y_train, self.reg.predict(self.X_train))}")
        except Exception as e:
            err_ty,er_msg,er_line = sys.exc_info()
            print(f"Error from line no : {er_line.tb_lineno} due to {err_ty} reason was : {er_msg}")
    def testing(self):
        try:
            print(f"Test Accuracy : {r2_score(self.y_test, self.reg.predict(self.X_test))}")
            print(f"Test Loss : {root_mean_squared_error(self.y_test, self.reg.predict(self.X_test))}")
        except Exception as e:
            err_ty,er_msg,er_line = sys.exc_info()
            print(f"Error from line no : {er_line.tb_lineno} due to {err_ty} reason was : {er_msg}")
    def sample_input(self,p):
        try:
            result = self.reg.predict([[p]])[0]
            print(f"Sample Prediction was : {result}")
        except Exception as e:
            err_ty,er_msg,er_line = sys.exc_info()
            print(f"Error from line no : {er_line.tb_lineno} due to {err_ty} reason was : {er_msg}")

if __name__ == "__main__":
    try:
        obj = SLR("Salary_Data.csv")
        obj.training()
        obj.testing()
        obj.sample_input(15)
    except Exception as e:
        err_ty, er_msg, er_line = sys.exc_info()
        print(f"Error from line no : {er_line.tb_lineno} due to {err_ty} reason was : {er_msg}")