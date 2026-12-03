from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum
from typing import List


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)


    @model_validator(mode="after")
    def validate_mission(self):
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with M")
        
        has_leader = False

        for member in self.crew:
            if member.rank == Rank.COMMANDER or member.rank == Rank.CAPTAIN:
                has_leader = True
        
        if not has_leader:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )
        
        if self.duration_days > 365:
            experienced_count = 0

            for member in self.crew:
                if member.years_experience >= 5:
                    experienced_count += 1
            
            if experienced_count / len(self.crew) < 0.5:
                raise ValueError(
                    "Long missions require at least 50% experienced crew"
                )
        
        for member in self.crew:
            if not member.is_active:
                raise ValueError("All crew members must be active")

        return self


sarah = CrewMember(
    member_id="CM001",
    name="Sarah Connor",
    rank=Rank.COMMANDER,
    age=35,
    specialization="Mission Command",
    years_experience=12
)

john = CrewMember(
    member_id="CM002",
    name="John Smith",
    rank=Rank.LIEUTENANT,
    age=32,
    specialization="Navigation",
    years_experience=6
)

alice = CrewMember(
    member_id="CM003",
    name="Alice Johnson",
    rank=Rank.OFFICER,
    age=29,
    specialization="Engineering",
    years_experience=2
)

crew = [sarah, john, alice]

mission = SpaceMission(
    mission_id="M2024_MARS",
    mission_name="Mars Colony Establishment",
    destination="Mars",
    launch_date=datetime(2024, 6, 1, 10, 0),
    duration_days=900,
    crew=crew,
)