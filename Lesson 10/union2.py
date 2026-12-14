all_students = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
chess = {1, 2, 3, 4}
robotics = {3, 4, 5, 6, 7}
drama = {8, 9, 10}

union = chess | robotics
print("Chess OR Robotics:", union)

intersection = chess & robotics
print("Chess AND Robotics:", intersection)

total_students = len(all_students)

p_chess = len(chess) / total_students
p_robotics = len(robotics) / total_students
p_intersection = len(intersection) / total_students

p_union = p_chess + p_robotics - p_intersection
print("P(chess):", p_chess)
print("P(robotics):", p_robotics)
print("P(chess AND robotics):", p_intersection)
print("P(chess OR robotics) using addition rule:", p_union)

p_union_2 = len(union) / total_students
print("P(chess OR robotics) using union size:", p_union_2)
print("Do the answers match?", p_union == p_union_2)

chess_drama = chess & drama
print("Chess AND Drama:", chess_drama)

p_chess_drama_union = (len(chess) + len(drama)) / total_students
print("P(chess OR drama):", p_chess_drama_union)
winning = 2
total = 5
p_with_replacement = winning / total
print("With replacement:", p_with_replacement, "- independent")
p_without_replacement = (winning - 1) / (total - 1)
print("Without replacement:", p_without_replacement, "- dependent")