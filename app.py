import pickle as pk
from flask import Flask,render_template,request
app = Flask(__name__)
model = pk.load(open('mode.pkl','rb'))
@app.route('/')
def server_connect():
    return render_template('index.html')
@app.route('/predict',methods = ['POST','GET'])
def predict():
    values =[]
    for i in range (1,8):
        value = request.form[f'name{i}']
        if i == 2:
            if value.lower() == 'yes':
                values.append(1)
            elif value.lower() == 'no':   
                values.append(0)
        elif i == 4:
            if value.lower() == 'never':
                values.append(0)
            elif value.lower() == 'sometimes':
                values.append(1)
            elif value.lower() == 'always':
                values.append(2)
        elif i == 5:
            if value.lower() == 'yes':
                values.append(1)
            elif value.lower() == 'no':
                values.append(0)
        elif i == 6:
            if value.lower() == 'yes':
                values.append(1)
            elif value.lower() == 'no':
                values.append(0)
        elif i == 7:
            if value.lower() == 'yes':
                values.append(1)
            elif value.lower() == 'no':
                values.append(0)
        else:
            values.append(value)
    pred = model.predict([values])
    if pred[0] == 1:
        prediction = 'The student is likely to pass the exam.'
    else:       
        prediction = 'The student is likely to fail the exam.'
    return render_template('index.html',prediction = prediction)
if __name__ == '__main__':
    app.run(debug = True)