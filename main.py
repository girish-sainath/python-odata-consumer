import requests

# comment on first run so you get the generated package
import generated.trippin
from odata import ODataService

def test_trippin():
    session = requests.Session()

    service = ODataService(
        url="https://services.odata.org/v4/TripPinServiceRW",
        session=session,
        base=generated.trippin.ReflectionBase,  # comment on first run
        reflect_entities=True,
        reflect_output_package="generated.trippin")
    People = generated.trippin.People

    q = service.query(People)

    values = q.all()
    for value in values:
        print(f"People {value.FirstName} {value.LastName}")
        service.values(value)


if __name__ == '__main__':
    test_trippin()
