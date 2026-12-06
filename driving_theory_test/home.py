from flask import Blueprint, current_app, render_template, send_from_directory

bp = Blueprint("home", __name__, url_prefix="/")


@bp.route("/")
def home():
    return render_template("home/cover.html")


@bp.route("/renewal")
def renewal():
    return render_template("home/renewal.html")


@bp.route("/about")
def about():
    return render_template("home/about.html")


# Crawlers and browsers only look for these at the site root, not under /static/
@bp.route("/robots.txt")
def robots_txt():
    return send_from_directory(current_app.static_folder, "robots.txt", mimetype="text/plain")


@bp.route("/sitemap.xml")
def sitemap_xml():
    return send_from_directory(current_app.static_folder, "sitemap.xml", mimetype="application/xml")


@bp.route("/favicon.ico")
def favicon():
    return send_from_directory(current_app.static_folder, "favicon.ico", mimetype="image/vnd.microsoft.icon")
