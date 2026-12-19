from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    abort
)

from app.models.task_model import TaskModel

task_bp = Blueprint("tasks", __name__)


@task_bp.route("/", methods=["GET"])
def index():
    TaskModel.initialize()

    status_filter = request.args.get("status", "all")
    tasks = TaskModel.get_all(status_filter)

    return render_template(
        "index.html",
        tasks=tasks,
        status_filter=status_filter
    )


@task_bp.route("/tasks", methods=["POST"])
def create_task():
    title = request.form.get("title", "")

    if TaskModel.create(title):
        return redirect(url_for("tasks.index"))

    return redirect(url_for("tasks.index"))


@task_bp.route("/tasks/<int:task_id>", methods=["GET"])
def task_detail(task_id):
    task = TaskModel.get_by_id(task_id)

    if task is None:
        abort(404)

    return render_template(
        "detail.html",
        task=task
    )


@task_bp.route("/tasks/<int:task_id>/toggle", methods=["POST"])
def toggle_task(task_id):
    task = TaskModel.get_by_id(task_id)

    if task is None:
        abort(404)

    TaskModel.toggle_status(task_id)

    return redirect(url_for("tasks.index"))


@task_bp.route("/tasks/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id):
    task = TaskModel.get_by_id(task_id)

    if task is None:
        abort(404)

    TaskModel.delete(task_id)

    return redirect(url_for("tasks.index"))


@task_bp.app_errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404
