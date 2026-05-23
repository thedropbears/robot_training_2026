# 2026 Training Session 2

## Part 1 Refresher

Go Over the different types we often have access to to represent types

DO this on the board in a sort of rapid fire format if we can:

- ints
- floats
- chars
- bool
- strings (sometimes)

Review anaotomy of different parts of the code

- variable - use to store and recalll information as we need to
- if else - condition in program flow to either do one thing or another? Ask where we have seen this so far? input/state validation
- while -> loop to continue executing a part of code while a condition is true
- functions -> resuable block of code instructions to accomplish something. Ask what function we used most prominently last week? hint we used it to validate the state of our program as we stepped through it - print

Take a moment to get everyone registered with python online -> https://www.online-python.com/pyodide

Note everyone will need to be a bit more aware of some of the syntax of python starting now.

- Whitespace matters for indenting blocks notice that if else and while loops have their body code indented. in many lnaguages this is not technically reuqired. it is conventtion and people will hate you if you dont but in python it is requried
- colons at the end of declerations and the conditonal for if else and while

### 1_01

infinite loop issue -> increment the counter

### 1_02

conditionally defined variable -> give it a default variable or refactor the program

### 1_03

no validatation of discount means that we can gain money if the discount is greater than the price.

## Part 2 Simple Functions

Get them to recall that we use functions for reusble pieces of code

what might we have functions for on parts of the robot? ask them about the turret

we have functions for:

- move to (slew_to)
- is_close_to_limit
- get_angle

Notice that we can have functions for doing things, checking data, or evaluating something more complex.

### 2_01

what are the functions present in this example?

- print
- greet

which is the one we define ourselves?

Do you think this is a meaningful function to have defined? hard to say at this point but even simple one liners can be useful for interface layout

What do you think is going to happen if we run this program? Nothing
Switch to next one and what do we think

### 2_02

What are a and b here? They are placeholder variables that will be populated when we call a function. They are called parameters. very useful for making functions easier to reuse. we might have several functions like this in a calculator to handle all the different kinds of operations we do.

What do you notice about the types that get passed in here?
are they the same or different?
do you think thats good or bad?

show an example of two strings being joined.
show an example of adding a string and an int

### 2_03

Do you think the function is useful the way it is now?
Imagine this is a calculator program - can we chain the results of calling this function together?

we can use the return keyword to get data back from our functions. This si the final step for good interface design with fun ctions. You can design your code to supply some range of inputs and expect some range of outputs

### 2_04

Fill in my functions bby

## Part 3: Scoping

I think we want to spend a little time here but just get them to be aware of it. It will help with reading code a little and at least asking questions but not much else. I only bring it up to lead into instance variables, parameters, local variables when dealing with classes.

Ask them to recall what I said about programming. what kind of mind does it require? a precise one - you need to be as logical as possible and that sometimes goes against your intuituon.

The next thing to understand is whats called scope. Scope is all about where something exists and who is allowed to use it. this comes into account because one question you should be asking yourself when looking at code is what exists in my context and should I be touching things

### 3_01

What do you think is going to happen with this program?

### 3_02

What do you think is going to happen in this program?

### 3_03

What do you think is going to happen in this program? shadowing means that things break.

What levels of scope do you think we have on the robot?

### Wrap up

different mechanisms. why might this be helpful? the intake doesnt need to know about the shooter or the hopper for that matter to operate. we use something to join them and make them work together

## Part 4: Complex types Part 1

We use complex types you might hear the term class or struct to represent these.

### 4_01

What do you think about this sort of code. Do you think it scales well?
how many variables woulld we have if I had 30 students?
what about if I wanted to add another piece of information do define them

### 4_02

### 4_03

Who did their homework from last week to tell me what parts the intake has?

I want people to quickly write up their class for the intake
