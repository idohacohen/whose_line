from typing import List, Any
import os


def avg_diff(lst1: List[int], lst2: List[int]) -> float:
    """calculate the average difference between corresponding elements of two lists"""
    return sum([abs(i - j) for i, j in zip(lst1, lst2)]) / len(lst1)


def no_space(str_lst: List[str]) -> List[str]:
    """remove leading whitespace from each string in a list"""
    return [str.lstrip() for str in str_lst]


def remove_line_whitespace(paragraph: str) -> str:
    """remove leading and trailing whitespace from each line"""
    return '\n'.join([line.strip() for line in paragraph.split('\n')])


def has_dup(lst: List[Any]) -> bool:
    """check if a list has duplicate elements"""
    return len(lst) > len(set(lst))


def flatten(matrix: List[List[Any]]) -> List[Any]:
    """flatten a matrix to a list with all its elements"""
    return [i for lst in matrix for i in lst]


def grep(folder: str, pattern: str) -> List[str]:
    """return a list of all files in a folder that contain a given pattern"""
    return [file for file in os.listdir(folder) if os.access(file, os.R_OK) and os.path.isfile(file) and pattern in open(file, 'r').read()]


if __name__ == '__main__':
    print(avg_diff([1, 2, 1, 2], [2, 1, 2, 1]))
    print(no_space(["   string", "string    ", "\t\tstring\t", "\t"]))
    print(remove_line_whitespace("""
                                line
                                    Another Line\t
                                    \tMore lines
                                    \tthe line wont end!
                                    
                                    """))
    print(has_dup([1, 2, 3, 4]))
    print(has_dup(["a", "aa", "aa", "b"]))
    print(flatten([[2, 3, 4, 5], [3, 3, 2, 3], [2, 5, 3]]))
    print(grep('.', 'grep'))
