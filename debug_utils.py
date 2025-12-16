import inspect
from src import utils as u

print("GRADE_BOUNDARIES at runtime:")
print(u.GRADE_BOUNDARIES)
print()

print("GRADE_TO_CGPA at runtime:")
print(u.GRADE_TO_CGPA)
print()

print("score_to_grade(84.01):", u.score_to_grade(84.01))
print("score_to_grade(70):", u.score_to_grade(70))
print("score_to_grade(90):", u.score_to_grade(90))
print("score_to_grade(30):", u.score_to_grade(30))
print()

print("score_to_cgpa(84.01):", u.score_to_cgpa(84.01))
print("Function score_to_grade is defined in file:")
print(inspect.getsourcefile(u.score_to_grade))
print()

print("Source code of score_to_grade:")
print(inspect.getsource(u.score_to_grade))