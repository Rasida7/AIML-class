from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()





# @app.get("/items/{item_id}")
# def read_item(item_id: int, q: str | None = None):
#     return {"item_id": item_id, "q": q}



model = joblib.load("titanic_prediction_model.pkl")

# data=pd.DataFrame({
#     "Age":23,
#     "Pclass":1,
#     "SibSp":0,
#     "Parch":1,
#     "Gender":0
# })

# output = model.predict(X=[[data]])
# print(output)







@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/predict")
def predict(age,gender,p_class,sib_sp,parent_child):
    data=pd.DataFrame({
        "Age":[age],
        "Pclass":[p_class],
        "SibSp":[sib_sp],
        "Parch":[parent_child],
        "Gender":[0 if gender== "Male" else 1]
    })

    output = model.predict(data)
    return int(output[0])
    # print("age:",age)
    # print("gender:",gender)
    # print("p_class:",p_class)
    # print("sib_sp:",sib_sp)
    # print("parent_child:",parent_child)
    # return {"Hello": "World"}