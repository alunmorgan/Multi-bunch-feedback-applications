from mbf_applications.operational_codes.hardware_setup import (
    setup_sequencer_stage_data,
)


def test_setup_sequencer_stage_data():
    output = setup_sequencer_stage_data(
        duration=44,
        dwell=55,
        capture="TEST1",
        excitation="TEST2",
        excitation_level="TEST3",
        bank=33,
    )
    assert type(output) is dict
    assert output["duration"] == 44
    assert output["dwell"] == 55
    assert output["capture"] == "TEST1"
    assert output["excitation"] == "TEST2"
    assert output["excitation_level"] == "TEST3"
    assert output["bank"] == 33
    assert output["blanking"] == "Blanking"
    assert output["windowing"] == "Windowed"
    assert output["holdoff"] == 0
    assert output["tune_pll"] == "Ignore"
