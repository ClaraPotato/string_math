# string_math
This is my own personal project to create my own math class where I can control just how much percision I want in the decimals.
This class contains static functions that can always be called as well as intance functions can can act on a String_Math object

## Static Functions
* All static functions will return strings
### s_add(*args: str)
* Will add any number of arguments that are numbers formatted as strings
* Ex: _String_Math.s_add('2','-3','19.3')_
### s_mult(*args: str)
* Will multiply any number of arguments that are numbers formatted as strings
* Ex: _String_Math.s_mult('2','-3','1.2')
### s_div(num: str, den: str, depth: int=2, round: bool=False)
* Will divide two numbers (formatted as strings) to the chosen decimal places
* Rounding is rounding the wrong digit, I will correct soon.
* Ex: _String_Math.s_div('2','-4',5, False)_
### s_pow(num: str, p: str='2', depth: int=50)
* Will raise a number (formatted as a string) to the designated power (formatted as string).
* A depth is necessary if using a decimal as the power.
* Ex: _String_Math.s_pow('2','2.5',10)
### s_sqroot(n: str,depth: str=4)
* Will give you the square root of a chosen number (formatted as a string)
* Considering I already have nroot with a default square root, this method may be superfluous. 
* Ex: _String_Math.s_sqroot('9')
### s_nroot(num: str, root: str='2', depth: int=50)
* Allows you to get the nth root of any number (Formatted as a string)
* Ex: _String_Math.s_nroot('27','3')
### s_fact(num: str)
* Returns the factorial of a given number (formatted as a string)
* E: _String_num.s_fact('4')
