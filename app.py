import random
from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# 資料庫設定
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db = SQLAlchemy(app)

# 建立資料表
class Food(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    category = db.Column(db.String(100))
    rating = db.Column(db.Float)
    image = db.Column(db.String(500))
    link = db.Column(db.String(500))

@app.route('/add', methods=['GET', 'POST'])
def add_food():

    if request.method == 'POST':

        name = request.form['name']
        category = request.form['category']
        rating = request.form['rating']
        image = request.form['image']
        link = request.form['link']

        new_food = Food(
            name=name,
            category=category,
            rating=float(rating),
            image=image,
            link=link
        )

        db.session.add(new_food)
        db.session.commit()

        return redirect('/')

    return render_template('add.html')
@app.route('/random')
def random_food():

    foods = Food.query.all()

    random_food = random.choice(foods)

    return render_template(
        "random.html",
        food=random_food
    )
@app.route('/delete/<int:id>')
def delete_food(id):

    food = Food.query.get(id)

    db.session.delete(food)

    db.session.commit()

    return redirect('/')

@app.route('/food/<int:id>')
def food_detail(id):

    food = Food.query.get(id)

    return render_template(
        'food_detail.html',
        food=food
    )

@app.route('/')
def home():

    keyword = request.args.get('keyword')

    if keyword:
        foods = Food.query.filter(
            Food.name.contains(keyword)
        ).all()
    else:
        foods = Food.query.all()

    return render_template("index.html", foods=foods)

if __name__ == '__main__':
    
    with app.app_context():
        db.create_all()

        # 如果資料庫是空的，就加入預設資料
        if Food.query.count() == 0:

            food1 = Food(
                name='牛肉麵',
                category='台式料理',
                rating=4.8,
                image='https://images.unsplash.com/photo-1504674900247-0877df9cc836?q=80&w=1200&auto=format&fit=crop',
                link='https://www.google.com'
            )

            food2 = Food(
                name='拉麵',
                category='日式料理',
                rating=4.6,
                image='https://images.unsplash.com/photo-1557872943-16a5ac26437e?q=80&w=1200&auto=format&fit=crop',
                link='https://www.google.com'
            )

            db.session.add(food1)
            db.session.add(food2)

            db.session.commit()

    app.run(debug=True)