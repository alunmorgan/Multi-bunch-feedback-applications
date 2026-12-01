import datetime

import numpy as np
from mbf_applications.common import (
    construct_datestamped_filename,
    generate_sweep,
    hannwin,
    movmean,
    reconfigure_to_lists,
)


def test_hannwin_with_1D_array_input():
    output = hannwin(data=np.ones(10), dim=0)
    assert np.all(
        output
        == np.array(
            [
                0.0,
                0.11697777844051105,
                0.41317591116653485,
                0.75,
                0.9698463103929542,
                0.9698463103929542,
                0.75,
                0.41317591116653485,
                0.11697777844051105,
                0.0,
            ]
        )
    )


def test_hannwin_with_2D_array_input():
    output = hannwin(
        data=np.array([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]),
        dim=1,
    )
    assert np.all(
        output
        == np.array(
            [
                [
                    0.0,
                    0.11697777844051105,
                    0.41317591116653485,
                    0.75,
                    0.9698463103929542,
                    0.9698463103929542,
                    0.75,
                    0.41317591116653485,
                    0.11697777844051105,
                    0.0,
                ],
                [
                    0.0,
                    0.11697777844051105,
                    0.41317591116653485,
                    0.75,
                    0.9698463103929542,
                    0.9698463103929542,
                    0.75,
                    0.41317591116653485,
                    0.11697777844051105,
                    0.0,
                ],
            ]
        )
    )


def test_hannwin_with_list():
    output = hannwin(data=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], dim=0)
    assert output == [
        0.0,
        0.11697777844051105,
        0.41317591116653485,
        0.75,
        0.9698463103929542,
        0.9698463103929542,
        0.75,
        0.41317591116653485,
        0.11697777844051105,
        0.0,
    ]


def test_movmean_returns_empty_list_if_given_empty_list():
    output = movmean(data=[], window_size=2)
    assert type(output) is list
    assert output == []


def test_movmean_returns_expected_output():
    input_data = [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5]
    output = movmean(data=input_data, window_size=2)
    assert type(output) is list
    assert output == [
        1.0,
        1.0,
        1.5,
        2.0,
        2.0,
        2.5,
        3.0,
        3.0,
        3.5,
        4.0,
        4.0,
        4.5,
        5.0,
        5.0,
    ]


def test_reconfigure_to_lists_output_correct_type():
    test_input = [
        {"data1": 11, "data2": 22},
        {"data1": 33, "data2": 44},
        {"data1": 55, "data2": 66},
    ]
    output = reconfigure_to_lists(test_input)
    assert type(output) is dict
    assert list(output.keys()) == ["data1", "data2"]
    assert output["data1"] == [11, 33, 55]
    assert output["data2"] == [22, 44, 66]


def test_generate_sweep_outputs_expected_results():
    output = generate_sweep(sweep_start=11, sweep_end=22, sweep_step=3)
    assert type(output) is list
    assert output == [11, 14, 17, 20, 19, 16, 13, 11]


def test_generate_sweep_works_for_negative_sweep():
    output = generate_sweep(sweep_start=22, sweep_end=11, sweep_step=-3)
    assert type(output) is list
    assert output == [22, 19, 16, 13, 14, 17, 20, 22]


def test_cat_multi_dim():
    pass


def test_construct_datestamped_filename():
    ref_date = datetime.datetime(7777, 11, 22, 11, 44, 55)
    output = construct_datestamped_filename("TEST", c=ref_date)
    assert type(output) is str
    assert output == "TEST_22_11_7777_11-44-55"


def test_mode_to_frequency():
    pass
