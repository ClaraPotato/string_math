class String_Math:
    def __String_Math_Decorator(own_function):
        def check_values(obj, n):
            if type(n) == str:
                String_Math._String_Math__check_floats(n)
            if type(n) == object and not isinstance(n, String_Math):
                raise TypeError(f'{n} is not a String_Math object')
            return own_function(obj, n)
        return check_values
    
    def __init__(self, num: int | str | float):
        if type(num) == str:
            String_Math.__check_floats(num)
        self.__n = str(num)
    
    def __repr__(self):
        return f'{type(self).__name__}(value=\'{self.__n}\')'

    def __pos__(self):
        return String_Math(f'{self.__n}') if self.__n[0] != '-' else String_Math(self.__n[1:])
    
    def __neg__(self):
        return String_Math(f'-{self.__n}') if self.__n[0] != '-' else String_Math(self.__n[1:])
    
    def __abs__(self):
        return String_Math(self.__n) if self.__n[0] != '-' else String_Math(self.__n[1:])

    def __floor__(self):
        dot = self.__n.find('.')
        if dot == -1:
            return String_Math(self.__n)
        if self.__n[0] != '-':
            return String_Math(self.__n[:dot])
        else:
            t = String_Math.s_add(self.__n, '-1')
            dot = t.find('.')
            return String_Math(t[:dot])
    
    def __ceil__(self):
        dot = self.__n.find('.')
        if dot == -1:
            return String_Math(self.__n)
        if self.__n[0] != '-':
            t = String_Math.s_add(self.__n, '1')
            dot = t.find('.')
            return String_Math(t[:dot])
        else:
            return String_Math(self.__n[:dot])
        
    def __trunc__(self):
        dot = self.__n.find('.')
        if dot == -1:
            return String_Math(self.__n)
        else:
            return String_Math(self.__n[:dot])

    @property
    def n(self):
        return self.__n

    @__String_Math_Decorator
    def __add__(self, n: int | str | float | object):
        'Add a float. Returns another String_Math object'
        return String_Math(String_Math.s_add(self.__n, str(n)))

    @__String_Math_Decorator
    def __radd__(self, n: int | str | float):
        if isinstance(n, (int, float, str)):
            return String_Math(String_Math.s_add(self.__n, str(n)))
        else:
            return NotImplemented
    
    @__String_Math_Decorator
    def __iadd__(self, n: int | str | float | object):        
        self.__n = String_Math.s_add(self.__n, str(n))
        return self
    
    @__String_Math_Decorator
    def __mul__(self, n: int | str | float | object):
        'Mult by a float. Returns another String_Math object'
        return String_Math(String_Math.s_mult(self.__n, str(n)))
    
    @__String_Math_Decorator
    def __rmul__(self, n: int | str | float):
        if isinstance(n, (int, float, str)):
            return String_Math(String_Math.s_mult(self.__n, str(n)))
        else:
            return NotImplemented

    @__String_Math_Decorator
    def __imul__(self, n: int | str | float | object):
        self.__n = String_Math.s_mult(self.__n, str(n))
        return self

    @__String_Math_Decorator
    def __sub__(self, n: int | str | float | object):            
        if str(n)[0] == '-':
            float = str(n[1:])
        else:
            float = '-' + str(n)
            
        return String_Math(String_Math.s_add(self.__n, float))
    
    @__String_Math_Decorator
    def __rsub__(self, n: int | str | float):
        if isinstance(n, (int, float, str)):
            return String_Math(String_Math.__s_sub(str(n), self.__n))
        else:
            return NotImplemented

    @__String_Math_Decorator
    def __isub__(self, n: int | str | float | object):            
        if str(n)[0] == '-':
            float = str(n[1:])
        else:
            float = '-' + str(n)
            
        self.__n = String_Math.s_add(self.__n, float)
        return self

    @__String_Math_Decorator
    def __truediv__(self, n: int | str | float | object):
        'div by a float. Returns another String_Math object'
        return String_Math(String_Math.s_div(self.__n, str(n)))
    
    @__String_Math_Decorator
    def __rtruediv__(self, n: int | str | float):
        if isinstance(n, (int, float, str)):
            return String_Math(String_Math.s_div(str(n), self.__n))
        else:
            return NotImplemented
    
    @__String_Math_Decorator
    def __mod__(self, n: int | str | float | object):
        return String_Math(String_Math.s_mod(self.__n, str(n)))

    @__String_Math_Decorator    
    def __imod__(self, n: int | str | float | object):
        self.__n = String_Math(String_Math.s_mod(self.__n, str(n)))
        return self

    @__String_Math_Decorator
    def __itruediv__(self, n: int | str | float | object):
        self.__n = String_Math.s_div(self.__n, str(n))
        return self

    @__String_Math_Decorator    
    def __pow__(self, n: int | str | float | object):
        'raise to an integer power, can be positive or negative'
        return String_Math(String_Math.s_pow(self.__n, str(n)))
    
    @__String_Math_Decorator
    def __ipow__(self, n: int | str | float | object):
        self.__n = String_Math.s_pow(self.__n, str(n))
        return self

    @__String_Math_Decorator    
    def __eq__(self, n: int | str | float | object):
        obj = String_Math(str(n))
        tmp1 = self.__strip()
        tmp2 = obj.__strip()

        if tmp1 == tmp2:
            return True
        else:
            return False
    
    @__String_Math_Decorator
    def __lt__(self, n: int | str | float | object):            
        obj = String_Math(str(n))
        tmp1 = self.__strip()
        tmp2 = obj.__strip()

        if tmp1 < tmp2:
            return True
        else:
            return False
    
    @__String_Math_Decorator
    def __gt__(self, n: int | str | float | object):
        obj = String_Math(str(n))
        tmp1 = self.__strip()
        tmp2 = obj.__strip()

        if tmp1 > tmp2:
            return True
        else:
            return False

    @__String_Math_Decorator        
    def __le__(self, n: int | str | float | object):
        obj = String_Math(str(n))
        tmp1 = self.__strip()
        tmp2 = obj.__strip()

        if tmp1 <= tmp2:
            return True
        else:
            return False
    
    @__String_Math_Decorator    
    def __ge__(self, n: int | str | float | object):
        obj = String_Math(str(n))
        tmp1 = self.__strip()
        tmp2 = obj.__strip()

        if tmp1 >= tmp2:
            return True
        else:
            return False

    @__String_Math_Decorator    
    def __ne__(self, n: int | str | float | object):
        obj = String_Math(str(n))
        tmp1 = self.__strip()
        tmp2 = obj.__strip()

        if tmp1 != tmp2:
            return True
        else:
            return False
          
    def __str__(self):
        return self.n
    
    def __strip(self):
        if self.__n.find('.') != -1:
            return self.__n.strip('0').strip('.')
        else:
            return self.__n.lstrip('0')
        
    @staticmethod
    def __pad_numbers(x: str,pad: int,dir: str='left'):
        if x[0] == '-':
            x = x[1:]
            neg = True
        else:
            neg = False
        if dir == 'left':
            res = x.ljust(pad, '0')
        else:
            res = x.rjust(pad, '0')

        if neg == True:
            res = '-' + res
        return res

    @staticmethod
    def __get_longest(x: str):
        str_len = {}
        for a in x:
            str_len[a] = len(a)
        largest_key = max(str_len, key=str_len.get)
        return largest_key

    @staticmethod
    def s_add(*args: str):
        '''
        # Will add any number of integers or decimals passed as strings #
        # Will accept negatives. If you want to do subtract, just multiply your next variable by -1 before passing it as a string#
        # EX: 5-4-3 will become "s_add('5','-4','-3')"'''

        ## This function will add any number of decimals together without using the float data type, eliminating math rounding errors

        ## We need to test that all the arguments convert to float.
        ## We dont' need to store anything at this stage, just verifying that an exception is not raised.
        ## If this fails it will raise a 'TypeError'
        String_Math.__check_floats(*args)

        ## Here we are normalizing our data. We need to make sure the strings are all the same length
        ## So if we have '90.1' and '9' We end up with the strings '90.1' and '09.0'
        padded_args = String_Math.__norm_data(*args)
        ## The strings get swapped during this step, so [1] is the first argument[0] is the second

        ## Variable Decolaration
        prev = ''
        ans = ''
        carry = 0
        has_carry = False

        ## This loops through each digit in one string and adds it to the corresponding digit in the other string.
        for a in padded_args:
            digit = []
            if prev == '':
                for d in a[::-1]:
                    prev = d + prev
                continue
            if prev[0] == '-':
                if a[0] == '-':
                    prev = '-' + String_Math.s_add(prev[1:], a[1:])
                else:
                    prev = String_Math.__s_sub(a, prev[1:])
                continue
            elif a[0] == '-':
                prev = String_Math.__s_sub(prev,a[1:])
                continue
            while len(a) < len(prev):
                a = '0' + a
            for i in range(-1,-len(a)-1,-1):
                try:
                    a[i]
                except:
                    continue
                if a[i] == '.': ## We can't add the dots, but we will just insert them where we found them.
                    digit.insert(0,'.')
                    continue
                if a[i] == '-':
                    digit.insert(0,'-')
                ans = str(int(a[i])+int(prev[i]) + carry)
                if len(ans) > 1:
                    carry = int(ans[0])
                    ans = ans[1]
                    has_carry = True
                else:
                    has_carry = False
                    carry = 0
                digit.insert(0,ans)
            prev = ''.join(digit)
            if has_carry == True: ## If there is a leftover value to carry over, it will be added in this step
                prev = str(carry) + prev
                carry = 0
        return(prev.strip('0')) ## Returns the string, but removing all zeros that we may have left padded in.




    @staticmethod
    def s_mult(*args: str):
        '''
        # Will multiply any number of integers or decimals passed as strings. #
        # Does not handle negatives at this time. #'''
        ## This will multiply any number of decimals together as strings, avoiding math rounding errors.
        String_Math.__check_floats(*args) ## Verify that the values can be floats
        m1Neg = m2Neg = False

        zeros_added = 0
        for a in range(len(args)): ## This outer loop give us two arguments to work with to multiply, Then uses the result of the first run as an argument for the next
            if a == 0:
                m1 = args[0]
                m2 = args[1]

                if m1[0] == '-':
                    m1 = m1[1:]
                    m1Neg = True
                if m2[0] == '-':
                    m2 = m2[1:]
                    m2Neg = True
                if m2Neg and m1Neg:
                    m1Neg = m2Neg = False

            elif a == 1: ## we skip when the index is 1, because we already used that argument.
                continue
            else:
                m2 = args[a]
                if m1[0] == '-':
                    m1 = m1[1:]
                    m1Neg = True
                if m2[0] == '-':
                    m2 = m2[1:]
                    m2Neg = True
                if m2Neg and m1Neg:
                    m1Neg = m2Neg = False

            if not len(m1) > len(m2): ## To simply the math process, I've decided to ensure the longest length number is stored in m1. This mainly simplifies the process when doing something like 99999 * 9.
                m1, m2 = m2, m1
            string_list = []
            temp_ans = ''
            carry = 0
            res_list = []
            run = 0
            for i in m2[::-1]: ## We are going to loop through the smallest length number and multiply it by each digit of the longer. Each editional run it adds zeros to the end of the number
                if i == '.':
                    continue
                if run != 0:
                    zeros_added = 0
                    for r in range(run):
                        res_list.insert(0,'0')
                        zeros_added += 1
                run += 1
                for i1 in m1[::-1]: ## This innermost loop is looping through the largest length number.
                    if i1 == '.':
                        continue
                    temp_ans = str((int(i) * int(i1)) + carry)
                    if len(temp_ans) > 1:
                        carry = int(temp_ans[0])
                        temp_ans = temp_ans[1]
                    else:
                        carry = 0
                    res_list.insert(0, temp_ans)
                if carry != 0:
                    res_list.insert(0, str(carry))
                string_list.insert(0, ''.join(res_list))
                res_list = []
                carry = 0
                if len(string_list) == 1:
                    continue
                elif string_list[1] == '':
                    string_list = [string_list[0]]
                else:
                    tsl = String_Math.s_add(string_list[0],string_list[1])
                    string_list = []
                    string_list.insert(0, tsl.strip('.'))
            if len(string_list) == 1:
                m1 = ('-' if m1Neg or m2Neg else '') + ''.join(string_list)
            else:
                m1 = ('-' if m1Neg or m2Neg else '') + String_Math.s_add(string_list[0], string_list[1])




        ##This block is to add the dot in the correct place with the results
        dot_count = 0
        for a in args:
            if a.find('.') == -1:
                continue
            ## goal here is to count how many positions from the right the dot needs to go by adding up from each initial argument.
            dot_count += len(a) - a.find('.') - 1
        ## My addition function adds a '.' as part of the process, it needs to remove the dot here to still be usable.
        if m1.find('.') != -1:
            m1 = m1[:m1.find('.')] + m1[m1.find('.')+1:]
        if dot_count > 0:
            m1 = m1[:-dot_count] + '.' + m1[-dot_count:]
        return m1

    @staticmethod
    def __check_floats(*args: str):
        for a in args:
            try:
                float(a)
            except:
                raise TypeError(f'The strings must be able to be converted to float!\n\'{a}\' will not convert')
        return None

    @staticmethod
    def __norm_data(*args: str):
        ## This function will normalize the data to make sure all strings are the same length with the dot in the same place
        right_arguments = []
        left_arguments = []
        padded_r_args = []
        padded_l_args = []
        padded_args = []
        neg_numbers = []

        for a in args: ## This loop creates a list of arguments before the dot and a list of arguments after the dot
            if a[0] == '.':
                a = '0' + a
            if '.' not in a: ## Having a dot is required by the math, so if we don't have one, we will add it here.
                a += '.'
            aind = a.index('.')
            right_arguments.append(a[aind:])
            left_arguments.append(a[:aind])

        ## Below we find the longest of each and then pads with '0's to make them both equal before mashing everything back together again
        rlongest = String_Math.__get_longest(right_arguments)
        llongest = String_Math.__get_longest(left_arguments)
        if llongest[0] == '-':
            lpad = len(llongest)-1
        else:
            lpad = len(llongest)

        rpad = len(rlongest)

        for r in right_arguments:
            padded_r_args.insert(0,String_Math.__pad_numbers(r,rpad,'left'))
        for l in left_arguments:
            padded_l_args.insert(0,String_Math.__pad_numbers(l,lpad,'right'))

        for e in range(len(right_arguments)):
            padded_args.append(str(padded_l_args[e]) + (str(padded_r_args[e])))

        return padded_args

    @staticmethod
    def s_div(num: str, den: str, depth: int=2, round: bool=False):
        '''
        # Will divide two integers or decimals passed as strings #
        '''
        ## This function will divide two numbers to the requested percision points without utilizing decimals, avoiding rounding errors.
        ## This allows the user to chose whether or not to concatenate or round the final digit
        String_Math.__check_floats(num, den)
        numNeg = denNeg = False

        if num[0] == '-':
            num = num[1:]
            numNeg = True
        if den[0] == '-':
            den = den[1:]
            denNeg = True
        if numNeg and denNeg:
            numNeg = denNeg = False

        pad_args = String_Math.__norm_data(num, den)
        norm_args = String_Math.__norm_div(pad_args)
        num = norm_args[1]
        den = norm_args[0]

        res = []
        tres = str(int(num) // int(den))
        res.insert(0, tres)
        rem = str(int(num) % int(den))

        if rem != 0:
            res.append('.')
        elif rem == 0:
            return ''.join(res)

        for i in range(depth+1):
            tres = str((int(rem)*10) // int(den))
            res.append(tres)
            rem = str((int(rem)*10) % int(den))
            if rem == 0:
                break
        if round:
            if int(res[-1]) > 4:
                res[-2] = str(int(res[-2]) + 1)
                del res[-1]
            else:
                del res[-1]
        else:
            del res[-1]
        return  ('-' if numNeg or denNeg else '') + ''.join(res).strip('0')
    
    @staticmethod
    def s_mod(num: str, den: str):
        String_Math.__check_floats(num, den)
        numNeg = denNeg = False

        if num[0] == '-':
            num = num[1:]
            numNeg = True
        if den[0] == '-':
            den = den[1:]
            denNeg = True
        if numNeg and denNeg:
            numNeg = denNeg = False

        pad_args = String_Math.__norm_data(num, den)
        norm_args = String_Math.__norm_div(pad_args)
        num = norm_args[1]
        den = norm_args[0]
        return str(int(num) % int(den))

    @staticmethod
    def __norm_div(values: str):
        new_args = []
        for a in values:
            if a[-1] == '.':
                a = a.lstrip('0')
                new_args.append(a[:-1])
            else:
                multiplier = 10 ** (len(a) - a.find('.') -1)
                a = a[:a.find('.')] + a[a.find('.') + 1:]
                a = a.lstrip('0')
                new_args.append(a)
        return new_args

    @staticmethod
    def __s_sub(first: str, second: str):
        ## This is used to support the 's_add' function.

        ## We need to test that all the arguments convert to float.
        ## We dont' need to store anything at this stage, just verifying that an exception is not raised.
        ## If this fails it will raise a 'TypeError'
        String_Math.__check_floats(first, second)

        ## Here we are normalizing our data. We need to make sure the strings are all the same length
        ## So if we have '90.1' and '9' We end up with the strings '90.1' and '09.0'
        padded_args = String_Math.__norm_data(first, second)
        ## The strings get swapped during this step, so [1] is the first argument[0] is the second
        if float(padded_args[0]) >  float((padded_args[1])):
            neg = True
            first = padded_args[0]
            second = padded_args[1]
        else:
            neg = False
            first = padded_args[1]
            second = padded_args[0]
        ## Variable Decolaration
        prev = ''
        ans = ''
        carry = 0
        digit = []

        ## This loops through each digit in one string and subtracts it from the corresponding digit in the other string.
        for i in range(-1, -len(padded_args[1])-1, -1):
            if first[i] == '.':
                digit.insert(0,first[i])
                continue
            ans = str(int(first[i]) - int(second[i]) + carry)
            if int(ans) < 0:
                ans = str((int(first[i])+10) - int(second[i]) + carry)
                carry = -1
            else:
                carry = 0
            digit.insert(0,ans)
        if neg == True:
            digit.insert(0,'-')
        return ''.join(digit).strip('0')

    @staticmethod
    def s_sqroot(n: str,depth: str=4):
        '''
        Finds the sqare root. Only works for positive numbers.
        '''
        String_Math.__check_floats(n)
        if n.find('-') != -1:
            n = n.lstrip('0')

        guess = '1'
        res = String_Math.s_mult(guess, guess)
        p = 0
        d = '1'
        while True:
            while float(res) < float(n):
                guess = String_Math.s_add(guess,d)
                #print(f'The current guess is: {guess}')
                res = String_Math.s_mult(guess, guess)
                if res == n:
                    if guess[-1] == '.':
                        return guess[:-1]
                    return guess
            else:
                ##print(guess)
                guess = String_Math.s_add(guess, '-'+d)
                if len(guess) >= depth+2:
                    return guess
                d = '0.'+ ('0'*p) + '1'
                res = String_Math.s_mult(guess, guess)
                p += 1

    @staticmethod        
    def s_pow(num: str, p: str='2', depth: int=50):
        String_Math.__check_floats(num,p)
        res = num

        if float(p) == 0:
            return '1'
        if float(p) == 1:
            return res
        

        if p.find('.') != -1 and p[-1] != '.':
            denominator = 10 ** (len(p) - p.find('.') -1)
            numerator = p[:p.find('.')] + p[p.find('.') + 1:]
            print(f'res: {res}\t denominator: {denominator}')
            res = String_Math.s_nroot(res, str(denominator), depth)
            print(f'res: {res}')
            res = String_Math.s_pow(res, str(numerator))
            return res[:depth+2]

        if p[0] == '-':
            p = p[1:]
            p = p.strip('.')
            for i in range(int(p)-1):
                res = String_Math.s_div('1', res, depth)
        else:
            for i in range(int(p)-1):
                res = String_Math.s_mult(res, num)
        return res[:depth+2]

    @staticmethod    
    def s_nroot(num: str, root: str='2', depth: int=50):
        String_Math.__check_floats(num,root)
        if num.find('.') != -1:
            num = num.strip('0')
        root = root.lstrip('0')
        guess = '2'
        res = String_Math.s_pow(guess, root)
        p = 0
        d = '1'
        f = True
        while True:
            while float(res) < float(num):
                guess = String_Math.s_add(guess,d)
                res = String_Math.s_pow(guess, root)
                if res == num:
                    if guess[-1] == '.':
                        return guess[:-1]
                    return guess[:depth]
                f = False
            else:
                if f == True:
                    guess = '0'
                    f = False
                else:
                    guess = String_Math.s_add(guess, '-'+d)
                if len(guess) >= depth+2:
                    return guess
                d = '0.'+ ('0'*p) + '1'
                res = String_Math.s_pow(guess, root)
                p += 1

    @staticmethod    
    def s_fact(num: str): ## Only works with integers at this time. 
        '''
        Will find the factorial for any integer passed as a string.
        '''
        String_Math.__check_floats(num)
        if float(num) == 0 or float(num) == 1:
            return '1'
        num = str(int(float(num)))
        nums = num

        while float(num) > 1:
            num = String_Math.s_add(num,'-1')
            num = num[:-1]
            nums = num + ',' + nums
        *n, = nums.split(',')
        return String_Math.s_mult(*n)
