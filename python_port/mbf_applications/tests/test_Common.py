from mbf_applications.Common import movmean, reconfigure_to_lists


def test_hannwin():
    pass


def test_movmean_returns_empty_list_if_given_empty_list():
    pass


def test_movmean_returns_expected_output():
    input_data = [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5]
    output = movmean(data=input_data, window_size=3)
    assert type(output) is list
    assert output == []


def test_reconfigure_to_lists_output_correct_type():
    test_input = [
        {"data1": 11, "data2": 22},
        {"data1": 33, "data2": 44},
        {"data1": 55, "data2": 66},
    ]
    output = reconfigure_to_lists(test_input)
    assert type(output) is dict
    assert output.keys == ["data1", "data2"]


def test_generate_sweep_outputs_expected_results():
    pass


def test_generate_sweep_works_for_negative_sweep():
    pass


def test_slew_to_value_generates_expected_values():
    pass


def test_cat_multi_dim():
    pass


def test_construct_datestamped_filename():
    pass


def test_dir_list_gen():
    pass


def test_dir_list_gen_tree():
    pass


def test_get_variable():
    pass


def test_mode_to_frequency():
    pass


def test_save_to_archive():
    pass


def test_set_variable():
    pass


def test_sub_directories():
    pass


def test_tree_gen():
    pass


def test_update_index():
    pass


def test_make_index():
    pass


def test_update_all_indexes():
    pass
