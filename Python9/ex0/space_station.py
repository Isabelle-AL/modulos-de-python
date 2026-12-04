from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def main():
    station = SpaceStation(
        station_id="ISS001",
        name="International Space Station",
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime(2026, 11, 20)
    )

    if station.is_operational:
        operational = "Operational"
    else:
        operational = "Not Operational"

    print(f"""
SPACE STATION DATA
========================
ID: {station.station_id}
Name: {station.name}
Crew: {station.crew_size}
Power: {station.power_level}%
Oxygen: {station.oxygen_level}%
Maintenance: {station.last_maintenance}
Status: {operational}
Notes: {station.notes}
========================
""")

    print("\n========================================")
    print("Testing invalid station:")

    try:
        invalid_station = SpaceStation(
            station_id="ISS002",
            name="Invalid Space Station",
            crew_size=25,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(2026, 11, 20)
        )
        print(invalid_station)

    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
