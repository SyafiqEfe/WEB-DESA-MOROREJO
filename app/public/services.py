from typing import Optional

from app.models.announcement import Announcement
from app.models.agenda import Agenda
from app.models.gallery import Gallery
from app.models.news import News
from app.models.potential import Potential
from app.models.staff import Staff
from app.models.village import VillageProfile
from app.models.slider import Slider


class PublicService:
    @staticmethod
    def get_latest_news(limit: int = 5) -> list[News]:
        return News.query.filter_by(is_published=True).order_by(News.published_at.desc()).limit(limit).all()

    @staticmethod
    def get_latest_announcements(limit: int = 5) -> list[Announcement]:
        return Announcement.query.order_by(Announcement.published_at.desc()).limit(limit).all()

    @staticmethod
    def get_latest_agendas(limit: int = 5) -> list[Agenda]:
        return Agenda.query.order_by(Agenda.date.desc()).limit(limit).all()

    @staticmethod
    def get_gallery_items(limit: int = 12) -> list[Gallery]:
        return Gallery.query.order_by(Gallery.created_at.desc()).limit(limit).all()

    @staticmethod
    def get_staff_members() -> list[Staff]:
        return Staff.query.order_by(Staff.created_at.desc()).all()

    @staticmethod
    def get_village_profile() -> Optional[VillageProfile]:
        return VillageProfile.query.order_by(VillageProfile.id.desc()).first()

    @staticmethod
    def get_active_sliders() -> list[Slider]:
        return Slider.query.filter_by(active=True).order_by(Slider.order.asc()).all()

    @staticmethod
    def get_potentials() -> list[Potential]:
        return Potential.query.order_by(Potential.created_at.desc()).all()
