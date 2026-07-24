from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app.admin import admin_bp
from app.admin.forms import VillageProfileForm
from app.admin.services import AdminService
from app.models.user import User


@admin_bp.before_request
def require_admin():
    if not current_user.is_authenticated or not current_user.is_admin:
        return redirect(url_for("auth.login"))


@admin_bp.route("/")
@login_required
def dashboard():
    users_count = User.query.count()
    return render_template("admin/dashboard.html", users_count=users_count)


@admin_bp.route("/village-profile", methods=["GET", "POST"])
@login_required
def village_profile():
    form = VillageProfileForm()
    profile = AdminService.get_village_profile()

    if request.method == "GET" and profile:
        form.name.data = profile.name
        form.history.data = profile.history
        form.vision.data = profile.vision
        form.mission.data = profile.mission
        form.address.data = profile.address
        form.phone.data = profile.phone
        form.email.data = profile.email
        form.website.data = profile.website

    if form.validate_on_submit():
        data = {
            "name": form.name.data,
            "history": form.history.data,
            "vision": form.vision.data,
            "mission": form.mission.data,
            "address": form.address.data,
            "phone": form.phone.data,
            "email": form.email.data,
            "website": form.website.data,
        }
        AdminService.update_village_profile(data)
        flash("Profil desa berhasil disimpan.", "success")
        return redirect(url_for("admin.village_profile"))

    return render_template("admin/village_profile.html", form=form, profile=profile)
