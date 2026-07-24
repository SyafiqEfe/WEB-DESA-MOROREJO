from typing import Optional

from app.extensions import db
from app.models.village import VillageProfile


class AdminService:
    @staticmethod
    def get_village_profile() -> Optional[VillageProfile]:
        return VillageProfile.query.order_by(VillageProfile.id.desc()).first()

    @staticmethod
    def update_village_profile(data: dict) -> VillageProfile:
        profile = AdminService.get_village_profile()
        if profile is None:
            profile = VillageProfile(**data)
            db.session.add(profile)
        else:
            for key, value in data.items():
                setattr(profile, key, value)

        db.session.commit()
        return profile
