# from app import db

# class user(db.Model):
#     __tablename__="users"
#     __table_args__ = (
#         db.CheckConstraint(
#             "role IN ('individual', 'business', 'admin')",
#             name="users_role_check"
#         ),
#     )
#     id= db.Column(db.Integer,primary_key=True)
#     name=db.Column(db.String(100),nullable =False)
#     email=db.Column(db.String(150),nullable=False,unique=True)
#     password_hash=db.Column(db.String(20),nullable=False)
#     role=db.Column(db.String(255),nullable=False)
#     create_at=db.Column(db.DateTime,server_default=db.func.current_timestamp())
    
#     resources = db.relationship("Resource", backref="owner", lazy=True)
#     requests = db.relationship("ResourceRequest",backref="requester",lazy=True)
#     buying_transactions = db.relationship(
#         "Transaction",
#         foreign_keys="Transaction.buyer_id",
#         backref="buyer",
#         lazy=True
#     )

#     selling_transactions = db.relationship(
#         "Transaction",
#         foreign_keys="Transaction.seller_id",
#         backref="seller",
#         lazy=True
#     )
from app import db

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.current_timestamp()
    )

    __table_args__ = (
        db.CheckConstraint(
            "role IN ('individual', 'business', 'admin')",
            name="users_role_check"
        ),
    )

    resources = db.relationship("Resource", backref="owner", lazy=True)

    requests = db.relationship(
        "ResourceRequest",
        backref="requester",
        lazy=True
    )

    buying_transactions = db.relationship(
        "Transaction",
        foreign_keys="Transaction.buyer_id",
        backref="buyer",
        lazy=True
    )

    selling_transactions = db.relationship(
        "Transaction",
        foreign_keys="Transaction.seller_id",
        backref="seller",
        lazy=True
    )