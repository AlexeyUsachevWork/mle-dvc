import yaml
import pandas as pd
import joblib
#step.py


# 2
def helper_function1():
    # код необходимой функции #
    return

def helper_function2():
    # код необходимой функции #
    return

# 3
def main_function():
    with open('params.yaml', 'r') as fd:
        params = yaml.safe_load(fd)

    helper_function1()
    helper_function2()
    # код необходимой функции #
    return

# 4
if __name__ == '__main__':
    main_function()