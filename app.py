import flask
from flask import Flask #Flask is a class import from flask
from flask import request,render_template
import numpy as np
import pickle
import sklearn
from sklearn.linear_model import LinearRegression


with open('SLR_main_Model.pkl', 'rb') as t:
    reg=pickle.load(t)

app = Flask(__name__)#here object is created name app
@app.route('/')     #('/' means default) if user create link default open html file open
def main_page():
    return render_template('index.html')

@app.route( "/predict",methods=['GET','POST'])# GET 12 here
def fun3():
    a = [float(i) for i in request.form.values()]#'12'->12.0
    f = np.array([a]) # np.array([12.0]) ->2D
    sol=reg.predict(f)[0][0] #[[sol]]->sol[0][0]
    return render_template('index.html',prediction_text= sol)


if __name__ == '__main__':
    app.run(debug=True)    #link : 127.0.0.1   #here run object create a  link