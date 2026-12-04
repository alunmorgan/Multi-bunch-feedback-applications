import datetime

import numpy as np


def hannwin(data: list | np.ndarray, dim: int = 0) -> list | np.ndarray:
    """apply a hanning window to the data."""
    if type(data) is list:
        window = np.hanning(len(data))
        data_windowed = list(data * window)
    else:
        window = np.hanning(data.shape[dim])
        if len(data.shape) > 1:
            s = list(data.shape)
            s[dim] = 1
            data_windowed = data * np.tile(window, (s[0], s[1]))
        else:
            data_windowed = data * window
    return data_windowed


def movmean(data: list, window_size: int) -> list:
    i = 0
    # Initialize an empty list to store moving averages
    moving_averages = []

    # Loop through the array to consider every window.
    while i < len(data) - window_size + 1:
        # Calculate the average of current window
        window_average = sum(data[i : i + window_size]) / window_size

        # Store the average of current
        # window in moving average list
        moving_averages.append(window_average)

        # Shift window to right by one position
        i += 1
    return moving_averages


def reconfigure_to_lists(input_data: list[dict]) -> dict:
    """Change from a list of dictionaries to a dictionary of lists."""
    out: dict = {}
    data_field_names = input_data[0].keys()
    for field_name in data_field_names:
        out[field_name] = []
        for ke in range(len(input_data)):
            out[field_name].append(input_data[ke][field_name])

    return out


def generate_sweep(sweep_start: float, sweep_end: float, sweep_step: float) -> list:
    """Generate a sweep from start to end and back again."""
    sweep_vals = list(np.arange(sweep_start, sweep_end, sweep_step))
    sweep_vals.extend(
        list(
            np.arange(
                sweep_end - sweep_step,
                sweep_start,
                -sweep_step,
            )
        )
    )
    sweep_vals.extend([sweep_start])
    return sweep_vals


def pad_multi_dim(data: np.array, new_size: list[int]):
    """pads an array with NaN."""
    padding = {}
    for i in range(len(new_size)):
        temp_pad = new_size[i] - data.shape[i]
        if temp_pad >= 0:
            padding[i] = (0, temp_pad)

    padded_data = np.pad(
        data,
        padding,
        mode="constant",
        constant_values=0,  # FIXME the original code set these to NaN.
    )
    return padded_data


def cat_multi_dim(
    cat_dim: int, original_data: np.ndarray, new_data: np.ndarray
) -> np.ndarray:
    """concatinates multi-dimensional data in the cat_dim dimension,
    pads additional dimensions as neccessary.
    Returns the combined matrix.

    example: combined_data = cat_multi_dim(cat_dim,original_data, new_data)
    """
    # Padding the arrays to make them the same size in all dimensions except
    # the concatinating one
    original_data_size = original_data.shape
    new_data_size = new_data.shape
    max_sizes = [
        max(original_data_size[item], new_data_size[item])
        for item in range(len(original_data_size))
    ]
    # do not pad in cat_dim
    max_sizes[cat_dim] = 0
    padded_original = pad_multi_dim(original_data, max_sizes)
    padded_new = pad_multi_dim(new_data, max_sizes)

    combined_data = np.concatenate((padded_original, padded_new), axis=cat_dim)
    print(combined_data)
    return combined_data


def construct_datestamped_filename(name_str: str, c: datetime.datetime) -> str:
    """constructs a datestamped filename
    name_str is a identifier string added at the begining of the name.
    c is a datetime object.

    example filename = construct_filename('MBF', clock)
    """
    filename = f"{name_str}_{c.day:02d}_{c.month:02d}_{c.year}_{c.hour:02d}-{c.minute:02d}-{c.second:02d}"

    return filename


def sort_to_frequency_scale(
    RF: float, harmonic_number: int, tune: float, data: list[float]
):
    """converts a mode scan into the equivalent scan with frequencies."""
    x_data: list[float] = [
        RF / harmonic_number * (item + tune) for item in range(int(harmonic_number / 2))
    ]

    x_data.extend(
        [
            RF - (RF / harmonic_number) * (item + tune)
            for item in range((int(harmonic_number / 2)), (harmonic_number))
        ]
    )

    ind = np.argsort(x_data).tolist()
    print(ind)

    x_data_out = [x_data[i] for i in ind]
    data_out = [data[i] for i in ind]
    print(x_data_out)
    print(data_out)
    return x_data_out, data_out


def average_dict_list(data: list[dict]) -> list[dict]:
    data_out = {}
    for name in data[0].keys():
        if type(data[0][name]) is dict:
            new_list = []
            for hw in range(len(data)):
                new_list.append(data[hw][name])
            data_out[name] = average_dict_list(new_list)
        else:
            temp = []
            for ha in range(len(data)):
                temp.append(data[ha][name])
            data_out[name] = np.mean(temp)
    return data_out
