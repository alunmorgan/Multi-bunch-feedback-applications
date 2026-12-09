import csv
import datetime
import json
import os
import time

import scipy
from cothread.catools import FORMAT_TIME, caget, caput  # type: ignore

from mbf_applications.helper_functions import construct_datestamped_filename


def slew_to_value(existing_value, target_value, step, pv):
    for pp in range(
        existing_value,
        target_value,
        step,
    ):
        set_variable(pv, pp)
        time.sleep(0.5)


def dir_list_gen(directory_name: str, file_type: str) -> tuple[list[str], str]:
    """takes in a directory name and outputs the list of files filtered by file type.
    if a file type of 'dirs' is input it will output a list of directories.
    example
    names,directory_name = dir_list_gen('/home','mat')
    """
    names = []
    dirs = []
    with os.scandir(directory_name) as it:
        for entry in it:
            if not entry.name.endswith(file_type) and entry.is_file():
                names.append(entry.name)
            elif entry.is_dir():
                dirs.append(entry.name)

    if file_type == "dirs":
        names = dirs

    return names, directory_name


def dir_list_gen_tree(root_dir: str, filetype: str):
    """finds files of the requested type in current folder and all subfolders
    ignores hidden folders
    the absolute paths are returned.

    Example: [a dir_paths] =dir_list_gen_tree(root_dir, 'png')
    """
    paths = []
    for entry in os.listdir(root_dir):
        full_path = os.path.join(root_dir, entry)
        if os.path.isdir(full_path):
            paths.extend(dir_list_gen_tree(full_path, filetype=filetype))
        else:
            head, tail = os.path.split(full_path)
            if filetype in tail:
                paths.append(full_path)

    return paths


def get_variable(variable_names, system_type="EPICS", timeout=5, datatype=None):
    """function to get a set of variables.
    This abstraction allows easier porting:
     between EPICS and TANGO (and potentially others).
    """
    if system_type.upper() == "EPICS":
        values = caget(
            variable_names, timeout=timeout, datatype=datatype, format=FORMAT_TIME
        )
        timestamps = []
        for value in values:
            timestamps.append(value.datetime)

    elif system_type.upper() == "TANGO":
        raise ValueError(
            "getVariable:systemTypeError Tango calls are not yet implemented"
        )
    else:
        raise ValueError(
            "getVariable:systemTypeError "
            "alternative sytem calls are not yet implemented",
        )

    return values, timestamps


def save_to_archive(root_string, data):
    """Saves the requested variables in the given filename in a location
    detemined by the time_value.
    The relavent folder structure will be generated.

    Example: save_to_archive(root_string, what_to_save)
    """
    # Generating the required directory structure.
    tree_gen(root_string, data["time"])
    # construct filename and add it to the structure
    data["filename"] = construct_datestamped_filename(data["base_name"], data["time"])
    save_name = os.path.join(
        root_string,
        data["time"].yr,
        f"{data['time'].mth: 02d}",
        f"{data['time'].dy: 02d}",
        f"{data['filename']}",
    )
    scipy.savemat(f"{save_name}.mat", "data", "-v7.3")
    with open(f"{save_name}.json", "w") as f:
        json.dumps(data, f, indent=4)
    print(["Data saved to: , ", save_name])
    update_index(data=data, root_string=root_string, save_name=save_name)


def set_variable(variable_names, variable_values, system_type="EPICS"):
    """function to set a group of variables[''] This abstraction allows easier porting:
    # between EPICS and TANGO (and potentially others)."""

    if system_type.upper() == "EPICS":
        caput(variable_names, variable_values)
    elif system_type.upper() == "TANGO":
        raise ValueError(
            "setVariable:systemTypeErrorTango calls are not yet implemented"
        )
    else:
        raise ValueError(
            "setVariable:systemTypeError",
            "alternative sytem calls are not yet implemented",
        )


def sub_directories(main_dir: str) -> list[str]:
    """outputs a list of sub-directories of the input directory

    example: sub_dir = sub_directories(main_dir)
    """
    # finding the subdirectories
    sub_dirs = [str(entry) for entry in os.scandir(main_dir) if entry.is_dir()]

    return sub_dirs


def tree_gen(tree_root: os.PathLike[str], clk: datetime.datetime):
    """generates a directory structure using the datetime passed in as clk
    tree_root is where you want the subdirectories to be placed."""

    leaf = os.path.join(tree_root, f"{clk.year}", f"{clk.month: 02d}", f"{clk.day:02d}")

    # generating directory tree
    if not os.path.isdir(leaf):
        os.makedirs(leaf)


def update_index(data: dict, root_string: str, save_name: str) -> None:
    index_name = f"{data['base_name']}_index"
    timestamp = data["time"].strftime("%a %d %b %Y, %I:%M%p")
    location = os.path.join(root_string, f"{index_name}.csv")
    if not os.path.isfile(location):
        os.makedirs(location)
        print("New index file created")

    with open(
        os.path.join(root_string, f"{index_name}.csv"), "a", newline=""
    ) as csvfile:
        fw = csv.writer(csvfile, delimiter=",")
        fw.writerows([save_name, timestamp])


def make_index(application_type: str, ax: str | None, root_string: str) -> None:
    """Writes index files to speed up archive retrival.
    Args:
          application_type: either 'Growdamp', 'Bunch_motion', 'Modescan',
                              'Spectrum', 'LO_scan', 'system_phase_scan',
                              'clock_phase_scan'.
          ax: 'x', 'y', or 's'

    Example mbf_make_index('Growdamp', 'x')
    """
    # root_string, _2, _1 = system_config()
    if ax:
        filter_name = f"{application_type}_{ax}_axis"
    else:
        filter_name = f"{application_type}"

    datasets = dir_list_gen_tree(root_string, ".mat")
    wanted_datasets = [item for item in datasets if filter_name in item]

    print(f"Creating lookup index for {application_type} {ax}")
    if not wanted_datasets:
        print("No files to index")
    else:
        for dataset in wanted_datasets:
            data = scipy.io.loadmat(dataset)
            update_index(data, root_string, dataset)


def update_all_indexes(root_string: str):
    """updates all indexes in the data archive
    useful if something is corrupted."""
    make_index(application_type="LO_scan", ax=None, root_string=root_string)
    make_index(application_type="clock_phase_scan", ax=None, root_string=root_string)
    make_index(application_type="system_phase_scan", ax=None, root_string=root_string)
    make_index(application_type="Bunch_motion", ax=None, root_string=root_string)
    make_index(application_type="Spectrum", ax="x", root_string=root_string)
    make_index(application_type="Spectrum", ax="y", root_string=root_string)
    make_index(application_type="Spectrum", ax="s", root_string=root_string)
    make_index(application_type="Growdamp", ax="x", root_string=root_string)
    make_index(application_type="Growdamp", ax="y", root_string=root_string)
    make_index(application_type="Growdamp", ax="s", root_string=root_string)
    make_index(application_type="fll_phase_scan", ax="x", root_string=root_string)
    make_index(application_type="fll_phase_scan", ax="y", root_string=root_string)
    make_index(application_type="Modescan", ax="x", root_string=root_string)
    make_index(application_type="Modescan", ax="y", root_string=root_string)
    make_index(application_type="Modescan", ax="s", root_string=root_string)
    make_index(application_type="tunescan", ax="x", root_string=root_string)
    make_index(application_type="tunescan", ax="y", root_string=root_string)
    make_index(application_type="tunescan", ax="s", root_string=root_string)
