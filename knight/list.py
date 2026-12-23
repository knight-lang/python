from __future__ import annotations
from knight import Value, Stream, Literal, RunError, String
from typing import Optional
import re
import math

class List(Literal[list]):
	""" The list class in Knight. """

	REGEX: re.Pattern = re.compile(r'^@')

	@classmethod
	def parse(cls, stream: Stream) -> Optional[List]:
		"""
		Parses a List out from the stream.

		This returns `None` if the stream doesn't start with a digit.
		"""
		return cls([]) if stream.matches(List.REGEX) else None

	def join(self, sep: str) -> str:
		"""
		Converts all elements in `self` to a string, then joins them with `sep`
		"""
		return sep.join(map(str, self.data))

	def __str__(self) -> str:
		""" Converts `self` to a string. """
		return self.join('\n')

	def __int__(self) -> int:
		""" Returns how many elements are in `self`. """
		return len(self.data)

	def __iter__(self):
		return iter(self.data)

	def __repr__(self) -> str:
		return repr(self.data)

	def __add__(self, rhs: Value) -> List:
		""" Converts `rhs` to a list and concatenates it with `self`. """
		return List(list(self) + list(rhs))

	def __mul__(self, rhs: Value) -> List:
		""" Converts `rhs` to an int and replicates `self` that many times. """
		return List(list(self) * int(rhs))

	def __pow__(self, rhs: Value) -> String:
		""" Converts `rhs` to a string, then joins self by it. """
		return String(self.join(str(rhs)))

	def __lt__(self, rhs: Value) -> bool:
		""" Converts `rhs` to a list, then sees if self is less than it. """
		return list(self) < list(rhs)

	def __gt__(self, rhs: Value) -> bool:
		""" Converts `rhs` to a list, then sees if self is greater than it. """
		return list(self) > list(rhs)
