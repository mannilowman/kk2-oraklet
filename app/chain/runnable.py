from abc import ABC, abstractmethod
from typing import TypeVar, Generic

Input = TypeVar("Input")
Output = TypeVar("Output")

class Runnable(ABC, Generic[Input, Output]):
    
    @abstractmethod
    def invoke(self, input: Input) -> Output:
        pass

    def __or__(self, other: "Runnable") -> "RunnableSequence":
        return RunnableSequence(self, other)


class RunnableSequence(Runnable):
    
    def __init__(self, first: Runnable, second: Runnable):
        self.first = first
        self.second = second

    def invoke(self, input):
        result = self.first.invoke(input)
        return self.second.invoke(result)