from __future__ import annotations
from knight import Value, Stream, Literal, RunError
from typing import Optional
import re
import math

class Integer(Literal[int]):
	"""
	The number class in Knight.

	As per the Knight specs, the only number type within Knight is
	integral numbers. As such, we use Python's builtin `int` class.
	"""

	REGEX: re.Pattern = re.compile(r'^\d+')

	@classmethod
	def parse(cls, stream: Stream) -> Optional[Integer]:
		"""
		Parses a Integer out from the stream.

		This returns `None` if the stream doesn't start with a digit.
		"""
		if match := stream.matches(Integer.REGEX):
			return cls(int(match))
		return None

	def __iter__(self):	
		for number in str(self):
			yield Integer(int(number))

	def __add__(self, rhs: Value) -> Integer:
		""" Converts `rhs` to an `int` and adds it to `self.` """
		return Integer(int(self) + int(rhs))

	def __sub__(self, rhs: Value) -> Integer:
		""" Converts `rhs` to an `int` and subtracts it from `self.` """
		return Integer(int(self) - int(rhs))

	def __mul__(self, rhs: Value) -> Integer:
		""" Converts `rhs` to an `int` and multiples it by it `self.` """
		return Integer(int(self) * int(rhs))

	def __floordiv__(self, rhs: Value) -> Integer:
		"""
		Converts `rhs` to an `int` and divides `self` by it, with the
		division operation conforming to the Knight specs.

		This will raise a `RunError` if `rhs` is zero.
		"""
		if rhs_int := int(rhs):
			return Integer(math.trunc(int(self) / rhs_int))
		else:
			raise RunError('Cannot divide by zero!')

	def __mod__(self, rhs: Value) -> Integer:
		"""
		Converts `rhs` to an `int` and modulos `self` by it, with the
		modulo operation conforming to the Knight specs.

		This will raise a `RunError` if `rhs` is zero.
		"""
		if rhs_int := int(rhs):
			return Integer(int(self) % rhs_int)
		else:
			raise RunError('Cannot modulo by zero!')

	def __pow__(self, rhs: Value) -> Integer:
		"""
		Converts `rhs` to an `int` and exponentiates `self` by it, with
		the power of operation conforming to the Knight specs.
		"""
		return Integer(math.trunc(int(self) ** int(rhs)))

	def __lt__(self, rhs: Value) -> bool:
		""" Checks to see if `self` is numerically less than `rhs`. """
		return int(self) < int(rhs)

	def __gt__(self, rhs: Value) -> bool:
		""" Checks to see if `self` is numerically greater than `rhs`. """
		return int(self) > int(rhs)
