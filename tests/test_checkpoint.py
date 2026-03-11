from calendar_workflow.checkpoint import CHECKPOINT_PATH, read_checkpoint, write_checkpoint


def test_write_and_read_checkpoint() -> None:
    if CHECKPOINT_PATH.exists():
        CHECKPOINT_PATH.unlink()
    write_checkpoint('testing', {'ok': True})
    payload = read_checkpoint()
    assert payload is not None
    assert payload['stage'] == 'testing'
    assert payload['details']['ok'] is True
    CHECKPOINT_PATH.unlink(missing_ok=True)
