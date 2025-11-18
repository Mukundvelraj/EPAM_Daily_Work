#Create an iterator class that only returns prime numbers from a given list.
class Prime: 
    def __init__(self,Num): 
        self.value = Num 
        self.index = 0 
    def __iter__(self): 
        return self 
    
    def __next__(self): 
        while self.index < len(self.value): 
            num = self.value[self.index] 
            self.index += 1 
            if self.prime_num(num): 
                return num 
        raise StopIteration 

    @staticmethod 
    def prime_num(n): 
        if n < 2: 
            return False 
        for i in range(2,int(n**0.5)+1): 
            if n % i == 0: 
                return False 
        return True 


list_num = [2,3,45,56,676,87,4,24,65,7,89,8,6] 

pr = Prime(list_num) 
for num in pr: 
    print(num, end=" ") 