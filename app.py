from flask import Flask, render_template
app = Flask(__name__)
posts =[
    {
        "title": "my first post", 
        "content": "это мой первый пост, буду выкладывать сюда новости.",
        "date": "04.01.2026"
    },
    {
      "title": "my second post", 
      "content": "это мой второй пост, сегодня я е лчипсы",
      "date": "05.01.2026"  
    }
]
@app.route("/")
def index():
    return render_template("posts.html", posts=posts)
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
