import os
import sys
import random

password = "admin123"  # hardcoded password - security issue

def CalculateSum(a,b):
    result = a+b
    return result

def process_data(data):
    # no docstring, complex logic
    if data:
        if len(data) > 0:
            if data[0] is not None:
                if isinstance(data[0], int):
                    if data[0] > 0:
                        if data[0] < 100:
                            return data[0] * 2
                        else:
                            return data[0] / 2
                    else:
                        return 0
                else:
                    return -1
            else:
                return None
        else:
            return []
    else:
        return False

class userManager:
    def __init__(self):
        self.users = []

    def addUser(self, name):
        self.users.append(name)

    def getUsers(self):
        return self.users

def evaluate_expression(expr):
    return eval(expr)  # security issue!

def very_long_line_function():
    some_very_long_variable_name_that_goes_on_and_on_and_on_and_on_and_on_and_on_and_on_and_on_and_on_and_on_and_on = 42
    return some_very_long_variable_name_that_goes_on_and_on_and_on_and_on_and_on_and_on_and_on_and_on_and_on_and_on_and_on