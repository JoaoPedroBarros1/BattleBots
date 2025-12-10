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