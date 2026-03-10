from calendar_workflow.flow import route_text


def test_route_text_for_family_event_mentions_icloud() -> None:
    output = route_text('Leticia em Curitiba')
    assert 'icloud' in output.casefold()
    assert 'Confirmação: sim' in output
