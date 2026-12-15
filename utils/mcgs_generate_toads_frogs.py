# Generate test cases
# See https://github.com/calr3/toads-and-frogs-erickson#grid-of-proved-cases
# for notation and grid of solved cases

# starting positions T^a .^b F^a (a toads, b empty squares, a frogs)

PRINT_B: bool = True
PRINT_W: bool = False

def write_header():
    print("{version 1.7}")

def write_case(a: int, b: int):
    print("\n[gen_toads]")
    print("1,1,1,0:", end = '') # see gen_toads.h for these parameters
    print("X" * a, end = '')
    print("." * b, end = '')
    print("O" * a, end = '')
    print(f" /* b = {b}, a = {a} */")

# check that case - G = 0
def write_minus_G(game: str):
    print(game)
    if PRINT_B:
        if PRINT_W:
            print("{B loss, W loss}")
        else:
            print("{B loss}")
    else:
        print("{W loss}")

def write_star():
    print("[up_star] *")

def write_star_result(a: int, b: int):
    write_case(a, b)
    write_minus_G("[up_star] *")

def write_result(b: str, w: str):
    if PRINT_B:
        if PRINT_W:
            print(f"{{B {b}, W {w}}}")
        else:
            print(f"{{B {b}}}")
    else:
        print(f"{{W {w}}}")

def write_zero(a: int, b: int):
    write_case(a, b)
    write_result("loss", "loss")
    
def write_unknown_result():
    if PRINT_B:
        if PRINT_W:
            print("{B , W }")
        else:
            print("{B }")
    else:
        print("{W }")
    
def write_value(a: int, b: int, value: str):
    write_case(a, b)
    if value == "0":
        write_result("loss", "loss")
    elif value == "*":
        write_minus_G("[up_star] *")
    elif value == "N":
        write_result("win", "win")
    else:
        print("unknown", value)
        assert False # todo add cases?

def write_values(a_start: int, b: int, value: list[str]):
    for a in range(a_start, a_start + len(value)):
        write_value(a, b, value[a - a_start])

def write_range(a_start: int, a_end: int, b: int, value: str):
    for a in range(a_start, a_end):
        write_value(a, b, value)

def write_all_values(b: int, value: list[str]):
    write_values(1, b, value)

def write_b1():
    b: int = 1 # all *
    for a in range(1, MAX + 1):
        write_star_result(a, b)

def write_b2():
    b = 2
    # 0, *, switch 1/8, rest all N
    write_zero(1, b)
    write_star_result(2, b)

    write_case(3, b)
    write_minus_G("[switch_game] (1/8 -1/8)")

    for a in range(4, MAX + 1):
        write_case(a, b)
        write_result("win", "win")
        #thermographs?

def write_b3():
    b = 3 # all * except (3,3) = 0
    write_star_result(1, b)
    write_star_result(2, b)
    write_zero(3, b)
    for a in range(4, MAX + 1):
        write_star_result(a, b)

def write_b4():
    b = 4 # all * except a=1 and a=4: 0
    write_zero(1, b)
    write_star_result(2, b)
    write_star_result(3, b)
    write_zero(4, b)
    for a in range(5, 13 + 1):
        write_star_result(a, b)

def write_b5(): 
    b = 5 # *, 0, 0, 0, then all *
    write_star_result(1, b)
    for a in range(2, 4 + 1):
        write_zero(a, b)
    for a in range(5, 10 + 1):
        write_star_result(a, b)

def write_b6():
    write_all_values(6, ["0", "0", "*", "0", "0", "*", "*", "*", "*"])
def write_b7():
    write_all_values(7, ["*", "*", "0", "0", "*", "*", "*", "*", "*"])
def write_b8():
    write_all_values(8, ["0", "0", "0", "*", "0", "*", "0", "*"])
def write_b9():
    write_all_values(9, ["*", "0", "0", "*", "0", "*", "*", "*"])
def write_b10():
    write_all_values(10, ["0", "0", "0", "0", "0", "0"])
    write_case(a=7, b=10)# not 0, not *, not *2
    write_result("win", "win")
    write_case(a=7, b=10)
    write_star()
    write_result("win", "win")
    write_case(a=7, b=10)
    print("[nimber] 2")
    write_result("win", "win")
    
    
def write_b11():
    write_all_values(11, ["*", "0", "0", "0", "*", "*", "*"])
def write_b12():
    write_range(a_start = 1, a_end = 5 + 1, b=12, value = "0")
    write_case(a=6, b=12) # not 0, not *
    write_result("win", "win")
    write_case(a=6, b=12)
    write_star()
    write_result("win", "win")
    
def write_b13():
    write_all_values(13, ["*", "*", "0", "0", "0", "0"])
def write_b14():
    write_all_values(14, ["0", "0", "*", "0", "0", "0"])
def write_b15():
    write_all_values(15, ["*", "0", "0", "0", "0", "*"])
def write_b16_to_30():
    write_range(a_start = 1, a_end = 5 + 1, b=16, value = "0")
    write_all_values(17, ["*", "0", "0", "0", "*"])
    write_range(a_start = 1, a_end = 5 + 1, b=18, value = "0")
    write_all_values(19, ["*", "*", "0", "0", "0"])
    write_range(a_start = 1, a_end = 5 + 1, b=20, value = "0")
    write_all_values(21, ["*", "0", "0", "0", "*"])
    write_range(a_start = 1, a_end = 5 + 1, b=22, value = "0")
    write_all_values(23, ["*", "0", "0", "0"])
    write_range(a_start = 1, a_end = 4 + 1, b=24, value = "0")
    write_all_values(25, ["*", "*", "0", "0"])
    write_range(a_start = 1, a_end = 4 + 1, b=26, value = "0")
    write_all_values(27, ["*", "0", "0", "0"])
    write_range(a_start = 1, a_end = 4 + 1, b=28, value = "0")
    write_all_values(29, ["*", "0", "*", "0"])
    write_range(a_start = 1, a_end = 4 + 1, b=30, value = "0")

A2_LIMIT: int = 1000+1

def write_a2_zeroes():
    a = 2
    for b in range(5, A2_LIMIT):
        if b % 6 != 1:
            write_case(a, b)
            write_result("loss", "loss")

def write_a2_stars():
    a = 2
    for b in range(7, A2_LIMIT, 6):
        assert b % 6 == 1
        write_star_result(a, b)

assert PRINT_B or PRINT_W
write_header()
MAX = 14
# write_b1()
# write_b2()
# write_b3()
# write_b4()
# write_b5()
# write_b6()
# write_b7()
# write_b8()
# write_b9()
# write_b10()
# write_b11()
# write_b12()
# write_b13()
# write_b14()
# write_b15()
# write_b16_to_30()
# write_a2_zeroes()
write_a2_stars()


