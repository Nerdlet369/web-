from flask import Flask,request,redirect
app = Flask(__name__)
app.config['SECRET_KEY'] = 'sdfaslfsda'

@app.get("/login")
def login():
    return "欢迎来到登录界面"
@app.get("/pub")
def pub():
    name = request.args.get('name')

    if name is None:
        return redirect("/login")
    else:
        return "发布页面!"

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=5070)