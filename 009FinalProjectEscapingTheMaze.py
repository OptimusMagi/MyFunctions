# Follow along the right edge of the wall

#What you need to know
# The function move() and turn_left()
# Either the test front_is_clear() or wall_in_front(), right_is_clear() or wall_on_right(), and at_goal().
# How to use a while loop if?elif?else statements.
# It might be useful to know how to use the negation of a test (not in Python).

#SOLUTION:
# def turn_right():
#    turn_left()
#    turn_left()
#    turn_left()

#to define that
#while not at_goal():
#if right_is_clear():
    #turn_right()
    #move()
    #provide an alternative condition
#elif front_is_clear():
    #move()
#else:
    #turn_left

# More on debugging, # problem worlds files compressed in "YupythonFolder"

#Get the robot to a starting position to the right side of the wall

#while front_is_clear():
    #move()
    #turn_left()

#while not at_goal():
#if right_is_clear():
    #turn_right()
    #move()
#elif front_is_clear():
    #move()
#else:
    #turn_left()
#NB

