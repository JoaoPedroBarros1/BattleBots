# BattleBots

## Project Overview

Similar to the Artificial Agents in Assignment 4, 
this game happens inside a map, but the bots battle one another.

### Relevant Classes

There are 3 relevant classes: `Game`, `Battlefield`, and `BaseBot`.

`Game` handles everything, from calling the map to be generated, 
to orchestrating which bot should act.
It also renders the objects to the screen.

`Battlefield` creates the map that the bots will battle on.

`BaseBot` is the base class, quite similar to the Artificial Agents bot.

What each class does will be explained in a more detailed manner later.

### Win conditions

This game is a Last Man Standing, so only the last bot remaining wins the game.

To eliminate other bots, one must move into the other bot's position, 
removing them from the game.

However, since there may be special behaviors, there is an idle limit, 
where if nothing interesting happens in a set amount of iterations, 
the game ends as a draw.

Common examples of a draw would be:
- Two `CowardBots` that always run away from each other;
- Two `NinjaBots` that will never leave their position.


## File Structure

#### Overview

In the root, there are two different folders:

`handlers` - Stores every script implementation.

`tests` - Stores the tests from every implementation inside the handlers.

#### Paths

- Final_Project
    - handlers/
        - game.py
        - battlefield.py
        - bot_implementations/
            - base_bot.py
            - coward_bot.py
            - drunk_bot.py
            - ninja_bot.py
            - smart_bot.py
    - tests/
        - test_game.py
        - test_battlefield.py
        - bot_tests/
            - test_base_bot.py
            - test_coward_bot.py
            - test_drunk_bot.py
            - test_ninja_bot.py
            - test_smart_bot.py
    - ProjectNotebook.ipynb


## Classes

### Game

#### Overview

Handles all the functionalities of the game.

Stores both the map and the bots that are inside it, calling each one in order.

It checks for many things, but to break from the game's look,
there are two conditions:
- If the bots are stuck in an infinite round sequence, it declares a tie.
- If there is only one bot alive, declares it as the winner.

#### Variables and Methods

##### Instance variables
`battlefield` - `Battlefield` - Map object for the bots to battle on.

`bots` - `list[BaseBot]` - List of bots that will battle on the game.

`idle_limit` - `int, optional` - Used to avoid infinite loops, 
ending the game as a draw. Defaults to 50.

`idle_time_cooldown` - `float, optional` - Waiting time between 
bot's actions when nothing occurs. Defaults to 0.2

`action_time_cooldown` - `float, optional` - Waiting time between bot's 
actions when an important event occurs. Defaults to 0.8

##### Methods

`start()` - Starts the game loop. Ends when only one bot is left, 
or the `idle_limit` has been reached, declaring the game's result.

`draw_board()` - Prints the board into the console.



### Battlefield

#### Overview

Represents the map the bots will battle on.

#### Variables and Methods

##### Instance variables
`height` - `int` - Height of the map (includes 0).

`width` - `int` - Width of the map. Defaults to `height`.

##### Methods
`within_bounds(position)` - `bool` - Checks if given position is within bounds.

`draw()` - `List[List[str]]` - Matrix filled with dots to represent the map.



### BaseBot

#### Overview

Represents the base class for every other bot.

It is meant to be overridden by its subclasses,
but it also has a default implementation for `move()` and `draw()`.

#### Variables and Methods

##### Class variables
`MOVEMENT_OPTIONS` - `Tuple[Tuple[int, int]]` - Options that the bot has to
move. Assigned to `((0, 1), (0, -1), (1, 0), (-1, 0))`

##### Instance variables
`posision` - `Tuple[int, int]` - Position of the bot in the map.

`icon` - `str` - Character used to draw the bot to the screen.

##### Methods
`evaluate(bots, battlefield)` - `Tuple[int, int]` - Gets where the 
bot wants to go, doesn't do any checks on its own.

`move(movement_vector)` - Adds the movement vector into the bot's position.

`_get_closest_bots(bots)` - `list[BaseBot]` - Sorts a list 
of bots based on their positions.

`_get_available_moves()` - `list[tuple[int, int]]` - Gets all the valid moves
that the bot can do.

`_new_pos(movement_vector)` - `tuple[int, int]` - Calculates the new position
of the bot if he were to apply the movement_vector.


## Implemented Bots

### BerserkBot

He lost his marbles! He doesn't care about winning or losing, he just wants
to stomp the closest thing next to him.

### CowardBot

Quite literally, he is a coward. He always flees from the closest bot to him.

### DrunkBot

He just goes wherever destiny wants him to go.
Shouldn't have partied with friends before the battle.

### SmartBot

The smartest guy in the club. He is able to see into the future and decide
which action will let him stay alive for longer.

If no imminent threat is found, he will try to corner the other bots to win.
(Although he doesn't take into account the fact that he may not have the
best priority, but he will not lose as well.)

## Unseen Difficulties

One of the things I didn't account for is that the movement is "even", there is
no diagonal movement to change order of the bot's attack pattern. (Like that
puzzle where the cop needs to catch the thief, but there is no triangle so that
he is able to move "2" blocks to make his movement odd.)

Think of a chess board. If two bots are in black squares, one square from
each other, the first one to move will always lose. This changed the game's
dynamic a bit, but not so much that it's boring to watch.

## Extra Credit

I'm doing a voxel-based game, and I'm trying to address the issue of complex
decision making. I've tinkered with Behavior Trees, Finite State Machines, etc.,
but when it comes to creating a smart character that can adapt to whatever I
throw at it, I didn't know how to do it that well.

I decided to use this project as an opportunity to see how I could develop
an AI like that. Essentialy I turned the game into how a `SmartBot` can win
against other bots in multiple environments, so that later on I'll be able
to implement a more complex system into my own game.

Honestly, I should have used composition instead of inheritance, the code
started to look like a mess, primarily because of all the dependencies. Also,
it's incredibly difficult to take into account every single action that all
the different bots can take - and there was only 3. Probably the most optimal
path would be to give a label to different strategies, like `Coward`,
`Unpredictable`, `Berserk`, and use that in case I want to expand those
strategies even more later on. Or maybe scratch this idea entirely and do a
one-size-fits-all approach, since it would take into account any action and
adapt to it specifically, regardless of the other bot's stratety. Well, now
I'm just rambling and just thinking what would be best in that occasion, so
I'll stop for now. Thank you for reviewing my project!
