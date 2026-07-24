from app.extensions import db


class TimestampMixin:
    created_at = db.Column(db.DateTime, server_default=db.func.now(), nullable=False)
    updated_at = db.Column(
        db.DateTime,
        server_default=db.func.now(),
        server_onupdate=db.func.now(),
        nullable=False,
    )


class SoftDeleteMixin:
    deleted = db.Column(db.Boolean, default=False, nullable=False)


from app.models.user import User  # noqa: F401
from app.models.village import VillageProfile  # noqa: F401
from app.models.news import News  # noqa: F401
from app.models.gallery import Gallery  # noqa: F401
from app.models.agenda import Agenda  # noqa: F401
from app.models.announcement import Announcement  # noqa: F401
from app.models.staff import Staff  # noqa: F401
from app.models.potential import Potential  # noqa: F401
from app.models.document import Document  # noqa: F401
from app.models.slider import Slider  # noqa: F401
from app.models.visitor import Visitor  # noqa: F401
