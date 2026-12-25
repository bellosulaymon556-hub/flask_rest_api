
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Resource, Api, reqparse, marshal_with, abort, fields

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db = SQLAlchemy(app)
api = Api(app)


# POST AND PUT REQUEST PARSER
user_args = reqparse.RequestParser()
user_args.add_argument(
    'name',
    type=str,
    required=True,
    help="Name cannot be blank"
)
user_args.add_argument(
    'email',
    type=str,
    required=True,
    help="Email cannot be blank"
)


# PATCH REQUEST PARSER
patch_args = reqparse.RequestParser()
patch_args.add_argument('name', type=str)
patch_args.add_argument('email', type=str)


# DATABASE MODEL
class UserModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(80), unique=True, nullable=False)

    def __repr__(self):
        return f"User(name={self.name}, email={self.email})"


# RESPONSE FIELDS
userFields = {
    'id': fields.Integer,
    'name': fields.String,
    'email': fields.String,
}


# USERS RESOURCE
class Users(Resource):

    # GET ALL USERS
    @marshal_with(userFields)
    def get(self):
        users = UserModel.query.all()
        return users

    # CREATE A USER
    @marshal_with(userFields)
    def post(self):
        args = user_args.parse_args()

        user = UserModel(
            name=args['name'],
            email=args['email']
        )

        db.session.add(user)
        db.session.commit()

        return user, 201


# SINGLE USER RESOURCE
class User(Resource):

    # GET ONE USER
    @marshal_with(userFields)
    def get(self, id):
        user = UserModel.query.filter_by(id=id).first()

        if not user:
            abort(404, message="User not found")

        return user

    # UPDATE USER PARTIALLY
    @marshal_with(userFields)
    def patch(self, id):
        args = patch_args.parse_args()

        user = UserModel.query.filter_by(id=id).first()

        if not user:
            abort(404, message="User not found")

        if args['name'] is not None:
            user.name = args['name']

        if args['email'] is not None:
            user.email = args['email']

        db.session.commit()

        return user

    # DELETE USER
    def delete(self, id):
        user = UserModel.query.filter_by(id=id).first()

        if not user:
            abort(404, message="User not found")

        db.session.delete(user)
        db.session.commit()

        return '', 204


# REGISTER RESOURCES
api.add_resource(Users, '/api/users/')
api.add_resource(User, '/api/users/<int:id>')


# HOME ROUTE
@app.route('/')
def home():
    return '<h1>Flask REST API</h1>'


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)
