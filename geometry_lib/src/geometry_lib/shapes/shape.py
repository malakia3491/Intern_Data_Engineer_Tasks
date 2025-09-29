import abc
import warnings
import numbers

class Shape(abc.ABC):
    NUMBER_MAX = 1e100
    NUMBER_MIN = 1e-323
    WARN_MIN_NUMBER = 1e-15 
    
    @abc.abstractmethod
    def area(self):
        pass
    
    def _is_valid_params(self, *args) -> bool:
        for number in args:                    
            if not isinstance(number, numbers.Number):
                raise ValueError("The input number must be number.")    
            
            if number > self.NUMBER_MAX:
                raise ValueError(f"Some number too large. Maximum allowed: {self.NUMBER_MAX}")               
            if number < self.NUMBER_MIN:
                raise ValueError(f"Some number is below numerical precision limits. Minimum allowed: {self.NUMBER_MIN}")
                    
            if number < self.WARN_MIN_NUMBER:
                warnings.warn(
                    f"Number {number} is very small. Area calculation may have "
                    "reduced precision due to floating-point limitations.",
                    UserWarning
                )