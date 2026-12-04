import datetime

import numpy as np

from mbf_applications.helper_functions import (
    cat_multi_dim,
    construct_datestamped_filename,
    generate_sweep,
    hannwin,
    movmean,
    pad_multi_dim,
    reconfigure_to_lists,
    sort_to_frequency_scale,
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


def test_pad_multi_dim():
    padded_data = pad_multi_dim(data=np.array([[22, 33], [33, 44]]), new_size=[0, 3])
    assert type(padded_data) is np.ndarray
    assert padded_data.shape[0] == 2
    assert padded_data.shape[1] == 3


def test_cat_multi_dim():
    output = cat_multi_dim(
        cat_dim=1,
        original_data=np.array([[22, 33], [33, 44]]),
        new_data=np.array([[55, 66, 77], [88, 99, 1010], [1111, 1212, 1313]]),
    )
    assert type(output) is np.ndarray
    assert np.all(
        output
        == [
            [22, 33, 55, 66, 77],
            [33, 44, 88, 99, 1010],
            [0, 0, 1111, 1212, 1313],
        ]
    )


def test_construct_datestamped_filename():
    ref_date = datetime.datetime(7777, 11, 22, 11, 44, 55)
    output = construct_datestamped_filename("TEST", c=ref_date)
    assert type(output) is str
    assert output == "TEST_22_11_7777_11-44-55"


def test_sort_to_frequency_scale():
    xdata, data_out = sort_to_frequency_scale(
        RF=555e6, harmonic_number=10, tune=0.22, data=list(range(10))
    )
    assert type(xdata) is list
    assert type(data_out) is list
    assert xdata == [
        12210000.0,
        43289999.99999994,
        67710000.0,
        98789999.99999994,
        123210000.00000001,
        154290000.0,
        178710000.0,
        209790000.0,
        234210000.0,
        265290000.0,
    ]
    assert data_out == [0, 9, 1, 8, 2, 7, 3, 6, 4, 5]


def test_average_dict_list():
    assert False
