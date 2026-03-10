from calendar_workflow.models import EventCategory
from calendar_workflow.router import route_event_request


def test_route_family_event_to_icloud_with_confirmation() -> None:
    routed = route_event_request("Leticia em Curitiba")
    assert routed.category is EventCategory.FAMILY
    assert routed.destination == "icloud"
    assert routed.needs_confirmation is True


def test_route_work_event_requires_confirmation() -> None:
    routed = route_event_request("Roger na Kaszek")
    assert routed.category is EventCategory.WORK
    assert routed.destination == "confirmar"
    assert routed.needs_confirmation is True


def test_route_personal_event_to_outlook() -> None:
    routed = route_event_request("Médico sexta 10h")
    assert routed.category is EventCategory.PERSONAL
    assert routed.destination == "outlook"
    assert routed.needs_confirmation is False
