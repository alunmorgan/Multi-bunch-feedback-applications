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


def test_setup_growdamp():
    assert False


def test_set_bank():
    assert False


def test_set_sequencer_state():
    assert False


def test_reestablish_tune_measurement():
    assert False


def test_setup_modescan():
    assert False


def test_setup_spectrum():
    assert False


def test_setup_bunch_motion():
    assert False


def test_frontend_detector_restore():
    assert False


def test_frontend_detector_setup():
    assert False


def test_mbf_pll_bank_setup():
    assert False


def test_mbf_pll_detector_setup():
    assert False


def test_mbf_pll_start():
    assert False


def test_pll_initial_setup_values():
    assert False


def test_pll_initialisation():
    assert False


def test_setup_feedback_for_bunch_train():
    assert False


def test_setup_tune_bunch_selection():
    assert False


def test_configure_tune_sweep():
    assert False


def test_setup_tunescan_over_modes():
    assert False


def test_setup_frontend_clock_phase_scan():
    assert False


def test_restore_frontend_clock_phase_scan():
    assert False


def test_setup_frontend_system_phase_scan():
    assert False


def test_restore_frontend_system_phase_scan():
    assert False


def test_setup_doris_target_phase_scan():
    assert False


def test_restore_doris_target_phase_scan():
    assert False


def test_restore_tunescan_over_modes():
    assert False


def test_restore_bunch_motion():
    assert False


def test_get_all_tunes():
    assert False


def test_get_operational_mode():
    assert False


def test_mbf_setup_wait_for_hw_trigger():
    assert False


def test_setup_operational_mode():
    assert False


def test_setup_pll_pi_scan():
    assert False


def test_restore_pll_pi_scan():
    assert False
