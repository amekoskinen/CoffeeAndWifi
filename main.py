from _csv import writer

from flask import Flask, render_template, request, url_for
from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm
from werkzeug.utils import redirect
from wtforms import StringField, SubmitField, SelectField
from wtforms.validators import DataRequired, URL
import csv

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secretkey§'
bootstrap = Bootstrap5(app)


class CafeForm(FlaskForm):
    cafe = StringField('Cafe name', validators=[DataRequired()])
    location = StringField('Cafe Location on Google Maps (URL)', validators=[DataRequired(),URL()])
    opening = StringField('Opening Time e.g. 8AM', validators=[DataRequired()])
    closing = StringField('Closing Time e.g. 5:30PM', validators=[DataRequired()])
    coffee_rating = SelectField('Coffee rating', choices=[("☕"),("☕☕"),("☕☕☕"),("☕☕☕☕"),("☕☕☕☕☕")])
    wifi_rating = SelectField('Wifi rating', choices=[("💪"),("💪💪"),("💪💪💪"),("💪💪💪💪"),("💪💪💪💪💪")])
    power_rating = SelectField('Power rating', choices=[("🔌"),("🔌🔌"),("🔌🔌🔌"),("🔌🔌🔌🔌"),("🔌🔌🔌🔌🔌")])
    submit = SubmitField('Submit')

@app.route("/")
def home():
    return render_template("index.html")


@app.route('/add', methods=["POST","GET"])
def add_cafe():
    form = CafeForm()
    if form.validate_on_submit():
        cafe = request.form.get("cafe")
        location = request.form.get("location")
        opening = request.form.get("opening")
        closing = request.form.get("closing")
        coffee_rating = request.form.get("coffee_rating")
        wifi_rating = request.form.get("wifi_rating")
        power_rating = request.form.get("power_rating")
        cafe_to_add = [f"{cafe}",f"{location}",f"{opening}",f"{closing}",f"{coffee_rating}",f"{wifi_rating}",f"{power_rating}"]
        with open("cafe-data.csv","a", newline='', encoding='utf-8') as cafe_data:
            writer_obj = writer(cafe_data)
            writer_obj.writerow(cafe_to_add)
        return redirect(url_for('cafes'))
    return render_template('add.html', form=form)


@app.route('/cafes')
def cafes():
    with open('cafe-data.csv', newline='', encoding='utf-8') as csv_file:
        csv_data = csv.reader(csv_file, delimiter=',')
        list_of_rows = []
        for row in csv_data:
            list_of_rows.append(row)
    return render_template('cafes.html', cafes=list_of_rows)


if __name__ == '__main__':
    app.run(debug=True)
