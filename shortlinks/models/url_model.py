from shortlinks import db
from datetime import datetime
from sqlalchemy import Integer, String, func, TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column

class Url(db.Model):
    __tablename__ = 'urls'

    id_url: Mapped[int] = mapped_column(primary_key=True)
    url_original: Mapped[str] = mapped_column()
    url_destino: Mapped[str] = mapped_column(unique=True)
    url_admin: Mapped[str] = mapped_column(unique=True)
    cliques: Mapped[int] = mapped_column(default=0)
    criado: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=True), server_default=func.now())
    