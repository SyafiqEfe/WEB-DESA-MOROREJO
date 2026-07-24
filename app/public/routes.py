from flask import render_template

from app.public import public_bp
from app.public.services import PublicService


@public_bp.route("/")
def home():
    profile = PublicService.get_village_profile()
    news = PublicService.get_latest_news()
    announcements = PublicService.get_latest_announcements()
    gallery_items = PublicService.get_gallery_items(6)
    sliders = PublicService.get_active_sliders()

    return render_template(
        "public/home.html",
        profile=profile,
        news=news,
        announcements=announcements,
        gallery_items=gallery_items,
        sliders=sliders,
    )


@public_bp.route("/profil")
def profile_page():
    profile = PublicService.get_village_profile()
    return render_template("public/profile.html", profile=profile)


@public_bp.route("/sejarah")
def history_page():
    profile = PublicService.get_village_profile()
    return render_template("public/history.html", profile=profile)


@public_bp.route("/visi-misi")
def vision_mission_page():
    profile = PublicService.get_village_profile()
    return render_template("public/vision_mission.html", profile=profile)


@public_bp.route("/perangkat-desa")
def staff_page():
    staff_members = PublicService.get_staff_members()
    return render_template("public/staff.html", staff_members=staff_members)


@public_bp.route("/berita")
def news_page():
    news = PublicService.get_latest_news(10)
    return render_template("public/news.html", news=news)


@public_bp.route("/galeri")
def gallery_page():
    gallery_items = PublicService.get_gallery_items(12)
    return render_template("public/gallery.html", gallery_items=gallery_items)


@public_bp.route("/agenda")
def agenda_page():
    agendas = PublicService.get_latest_agendas(10)
    return render_template("public/agenda.html", agendas=agendas)


@public_bp.route("/pengumuman")
def announcements_page():
    announcements = PublicService.get_latest_announcements(10)
    return render_template("public/announcements.html", announcements=announcements)


@public_bp.route("/potensi-desa")
def potentials_page():
    potentials = PublicService.get_potentials()
    return render_template("public/potentials.html", potentials=potentials)


@public_bp.route("/kontak")
def contact_page():
    return render_template("public/contact.html")
