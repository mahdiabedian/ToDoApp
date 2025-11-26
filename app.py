import os
from flask_cors import CORS
from flask import Flask, abort, render_template, make_response
from flask_restful import Resource, Api, reqparse, marshal_with, fields
from flask_sqlalchemy import SQLAlchemy

# file_dir=os.path.dirname(os.path.abspath(__file__))
# goal_path=os.path.join(file_dir,"sqlite.db")
app = Flask(__name__)
api = Api(app)
CORS(app)

# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///'+goal_path
# db=SQLAlchemy(app)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URI')
db = SQLAlchemy(app)


class ToDoModel(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    task=db.Column(db.String(200))
    summary=db.Column(db.String(500))

with app.app_context():
    db.create_all()

# todos={
#     1:{'task':'Write Hello world program','summary':'Write the code using python'},
#     2:{'task':'task2','summary':'writing task2'},
#     3:{'task':'task3','summary':'writing task3'}
# }

resource_fields={
    'id':fields.Integer,
    'task':fields.String,
    'summary':fields.String,
}
data_response={
    'data' : fields.String
}

task_post_args=reqparse.RequestParser()
task_post_args.add_argument('task',type=str,required=True,help='task is required')
task_post_args.add_argument('summary',type=str,required=True,help='summary is required')

task_put_args=reqparse.RequestParser()
task_put_args.add_argument('task',type=str)
task_put_args.add_argument('summary',type=str)

class ToDo(Resource):
    @marshal_with(resource_fields)
    def get(self,todo_id):
        todo=ToDoModel.query.filter_by(id=todo_id).first()
        if not todo:
            abort(404, 'Could not find the requested task')
        return todo
        # return todos[todo_id]
    @marshal_with(resource_fields)
    def post(self,todo_id):
        args = task_post_args.parse_args()
        todo=ToDoModel.query.filter_by(id=todo_id).first()
        if todo:
            abort(409,'Task already exists')
        new_todo=ToDoModel(task=args['task'] ,summary=args['summary'])
        db.session.add(new_todo)
        db.session.commit()
        # todos[todo_id]={'task':args['task'],'summary':args['summary']}
        # return todos[todo_id]
        return new_todo
    @marshal_with(resource_fields)
    def put(self,todo_id):
        args = task_put_args.parse_args()
        todo=ToDoModel.query.filter_by(id=todo_id).first()
        if not todo:
            abort(404, 'Could not find the requested task')
        if args['task']:
            todo.task=args['task']
            # todos[todo_id]['task']=args['task']
        if args['summary']:
            todo.summary=args['summary']
            # todos[todo_id]['summary']=args['summary']
        db.session.commit()
        return todo
        # return todos[todo_id]
    @marshal_with(data_response)
    def delete(self,todo_id):
        todo=ToDoModel.query.filter_by(id=todo_id).first()
        db.session.delete(todo)
        db.session.commit()
        return {"data":"todo deleted!"}
        # del todos[todo_id]
        # return todos

class ToDoList(Resource):
    @marshal_with(resource_fields)
    def get(self):
        todos=ToDoModel.query.all()
        return todos
api.add_resource(ToDoList,'/todos/')
api.add_resource(ToDo,'/todos/<int:todo_id>')


class IndexPage(Resource):
    def get(self):
        headers = {'Content-Type': 'text/html'}
        return make_response(render_template('index.html'), 200, headers)
# class HelloName(Resource):
#     def get(self , name):
#         return {'data': 'Hello {}'.format(name)}
api.add_resource(IndexPage, '/')
# api.add_resource(HelloName, '/<name>')


# @app.route('/')
# def hello_world():  # put application's code here
#     return 'Hello World!'


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
