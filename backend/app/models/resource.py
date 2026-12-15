
from app import db


class Resource(db.Model):
    __tablename__ = "resources"
    __table_args__ = (
        db.CheckConstraint("quantity > 0", name="resources_quantity_check"),
        db.CheckConstraint("price >= 0", name="resources_price_check"),
        db.CheckConstraint(
            "status IN ('available', 'reserved', 'unavailable')",
            name="resources_status_check"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)

    owner_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(50), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Numeric(10, 2), server_default="0")
    condition = db.Column(db.String(30))
    location = db.Column(db.String(150))
    status = db.Column(
        db.String(20),
        server_default=db.text("'available'")
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.current_timestamp()
    )
    requests = db.relationship(
        "ResourceRequest",
        backref="resource",
        lazy=True
    )