
from app import db


class ResourceRequest(db.Model):
    __tablename__ = "requests"
    __table_args__ = (
        db.CheckConstraint(
            "quantity > 0",
            name="requests_quantity_check"
        ),
        db.CheckConstraint(
            "status IN ('approved', 'pending', 'rejected', 'cancelled')",
            name="requests_status_check"
        ),
    )

    id = db.Column(db.Integer, primary_key=True)

    resource_id = db.Column(
        db.Integer,
        db.ForeignKey("resources.id"),
        nullable=False
    )

    requester_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    quantity = db.Column(db.Integer, nullable=False)

    status = db.Column(
        db.String(20),
        server_default=db.text("'pending'")
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.current_timestamp()
    )
    transaction = db.relationship("Transaction",
        backref="request",
        uselist=False,
        lazy=True
    )
