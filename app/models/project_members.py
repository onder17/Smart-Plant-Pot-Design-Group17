from sqlalchemy import Column, Integer, String

from app.core.database import Base


class ProjectMember(Base):

    __tablename__ = "project_members"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Member Information
    full_name = Column(String(150), nullable=False)

    student_number = Column(
        String(20),
        unique=True,
        nullable=False,
        index=True
    )

    department = Column(String(150), nullable=False)
