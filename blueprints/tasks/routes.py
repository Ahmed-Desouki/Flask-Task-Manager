from flask import Blueprint, render_template, request, redirect, url_for
from blueprints.app import db
from blueprints.tasks.models import Tasks

tasks= Blueprint('tasks', __name__, template_folder='templates', static_folder='static')

@tasks.route('/')
def index():
    task_list= Tasks.query.all()
    return render_template('tasks/index.html', tasks=task_list)

@tasks.route('/add_task', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        title= request.form.get('title')
        description = request.form.get('description')
        completed = 'completed' in request.form
        task = Tasks(title=title, description=description, completed=completed)
        db.session.add(task)
        db.session.commit()
        return redirect(url_for('tasks.index'))
    return render_template('tasks/add_task.html')

@tasks.route('/edit_task/<int:task_id>', methods=['GET', 'POST'])
def edit_task(task_id):
    task = Tasks.query.get(task_id)

    if task is None:
        return redirect(url_for('tasks.index'))

    if request.method == 'POST':
        task.title = request.form.get('title')
        task.description = request.form.get('description')
        task.completed = 'completed' in request.form
        db.session.commit()
        return redirect(url_for('tasks.index'))

    return render_template('tasks/edit_task.html', task=task)



@tasks.route('/delete_task/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    task = Tasks.query.get(task_id)

    if task is None:
        return redirect(url_for('tasks.index'))

    db.session.delete(task)
    db.session.commit()

    return redirect(url_for('tasks.index'))
