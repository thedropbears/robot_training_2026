# Training 2026

## Introduction to software

- We are going to build up to building some code that you can run on the robot over the next couple of weeks
- I will break you off into groups so that you are responsible for different parts of the robot together
- Before we get there we will deal with some basic programming elements and design

## Building Code

At its core I think software has two parts

- building representation of data
- building instructions to manipulate data

We are going to focus on that second aspect for a little while but before we continue what types of data do we have? 

- ints
- floats
- chars
- bool
- strings (sometimes)

these are the pieces of data we will be playing with for the next little bit.

### test how logical they are at thinking

Play a litte game:

  Who thinks they are good at following instructions?
  Who thinks they are good at writing instructions?

play a game and make some paper planes in pairs based on instructions they give one another out loud

Computers are very good at following instructions but turns out on the whole we are not very good at writing instructions

### Annatomoy of Code

If I have a simple program like this

``` python
x = 5

print(x)

if x < 4:
  print("Small")

while x < 10:
  print("Bigger")
  x = x + 1 

print("Done")
```

What is the order that things are going to be checked? top to bottom
How many things are done at once? only 1

what are the important different parts to this?
x -> variable we can store inormation in these
if -> decision. evaluates the condition to be true or false and then progresses along a branch
while -> loop. evaluates the condition to be true or false and repeats the inner block until the condition evaluates false and then stops
print -> function. a group of instructions to make something happen. in this case it will display text. there are some common standard functions or we can write our own

## Exercies

### Batch 1

- Put exercises up for them 1 by 1 and ask them to write down what they think will be printed out by following the exercise
- Stop after exercise 1 and ask if they think anything about this can be simplified? - no need to have == True or == false
- get them to rewrite program

#### 1_01

Alarm rings
Snooze alarm
Out of bed
Relax morning
Leave house

#### 1_02

Initial fail
Now passing
Average result
55

#### 1_03

Discount applied
Can afford
Still have money
10

### Batch 2

These are going to have bugs in them now. what do you think is going to happen?
Ask them if they can see the issue - if they can dont say it

#### 2_01

Ask them if they can see the issue

Variable doesnt exist

#### 2_02

Ask them if they can see the error?

unending loop. this kind of thing is very bad for a computer because in practice it will run at crazy speed and break all

#### 2_03

Run the first time and see everfything is fine
Change tired to be false

variable doesnt always get defined
This is a runtime error and as long as we are doing good testing its actually one of the preferred errors to have because its easy to diagnose

#### 2_04

Ask them if they can see the error?

nested check can never be true because of prevalidation. this is a logic errror which is a frustrating case to deal with because the program wont crash. computers are good at running isntructions but not at notifying you of intent failures