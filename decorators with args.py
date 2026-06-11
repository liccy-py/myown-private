# def changecase(n):
#   def changecase(func):
#     def myinner():                  # myinner erwartet kein Argument
#       if n == 1:
#         a = func().lower()
#       else:
#         a = func().upper()
#       return a
#     return myinner
#   return changecase

# @changecase(15)
# def myfunction(nam):                # in myfunction würde durch den Decorator @changecase() myinner eingesetzt werden.
#   return "Hello" + nam

# print(myfunction("Sunam"))          # Python macht intern myinner("Sunam") --> führt zu Fehlermeldung,
                                    # weil kein Argument erwartet wird

# LSG WÄRE:

def change_case(n):
    def decorator(func):
        def my_inner(*args, **kwargs):
            result = func(*args, **kwargs)
            if n == 1:
                return result.lower()
            else:
                return result.upper()
            return my_inner
        return decorator
    
@change_case(12)
def my_func(nam):
    return "Hello " + nam

print(my_func("Sunam"))

