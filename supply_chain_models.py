from sqlalchemy import String, ForeignKey, Table, Column, create_engine
from sqlalchemy.orm import Mapped, mapped_column, relationship, DeclarativeBase

URL_DATABASE = "mysql+pymysql://root:123456@localhost:3306/Session17_BTTH1_db"

engine = create_engine(URL_DATABASE, pool_size=10, max_overflow=20, pool_timeout=30)


class Base(DeclarativeBase):
    pass


package_truck = Table(
    "package_truck",
    Base.metadata,
    Column("package_id", ForeignKey("package.id"), primary_key=True),
    Column("truck_id", ForeignKey("truck.id"), primary_key=True),
)


class Warehouse(Base):
    __tablename__ = "warehouse"
    id: Mapped[int] = mapped_column(primary_key=True)
    warehouse_name: Mapped[str] = mapped_column(String(100))
    location: Mapped[str] = mapped_column(String(100))

    packages: Mapped[list["Package"]] = relationship(
        "Package", back_populates="warehouse"
    )


class Package(Base):
    __tablename__ = "package"
    id: Mapped[int] = mapped_column(primary_key=True)
    package_code: Mapped[str] = mapped_column(String(50), unique=True)
    weight: Mapped[float]
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouse.id"))

    warehouse: Mapped["Warehouse"] = relationship(
        "Warehouse", back_populates="packages"
    )

    waybill: Mapped["Waybill"] = relationship(
        "Waybill", back_populates="package", uselist=False
    )
    trucks: Mapped[list["Truck"]] = relationship(
        "Truck", secondary="package_truck", back_populates="packages"
    )


class Waybill(Base):
    __tablename__ = "waybill"
    id: Mapped[int] = mapped_column(primary_key=True)
    tracking_number: Mapped[str] = mapped_column(String(50))
    shipping_status: Mapped[str] = mapped_column(String(20))
    package_id: Mapped[int] = mapped_column(ForeignKey("package.id"), unique=True)

    package: Mapped["Package"] = relationship("Package", back_populates="waybill")


class Truck(Base):
    __tablename__ = "truck"
    id: Mapped[int] = mapped_column(primary_key=True)
    license_plate: Mapped[str] = mapped_column(String(20))

    packages: Mapped[list["Package"]] = relationship(
        "Package", secondary="package_truck", back_populates="trucks"
    )


Base.metadata.create_all(bind=engine)
