## unit1 p1
An agent is anything that observes its surroundings through sensors and changes them through actuators. A thermostat and a self-driving car are both agents.

## unit1 p2
A task can be described with four parts: the performance measure, the environment, the actuators and the sensors. Writing these down is the first step in designing an agent.

## unit1 p3
A rational agent picks the action that is expected to give the best value of its performance measure, using what it has perceived so far.

## unit2 p1
A star search always expands the node with the smallest value of f. The value f adds the cost already paid to reach the node and an estimate of the cost still to come.

## unit2 p2
Hill climbing keeps moving to a better neighbouring state. It can stop on a local maximum or on a flat area, even when a better solution exists elsewhere.

## unit2 p3
Breadth first search explores level by level and needs a lot of memory because it stores every node of the current level. Depth first search stores only the current path, so it needs much less memory.

## unit3 p1
In a two player game, minimax lets one player try to make the score as high as possible while the other player tries to make it as low as possible.

## unit3 p2
Alpha beta pruning cuts off parts of the game tree that cannot change the final choice. The answer stays the same, but fewer positions are examined.

## unit4 p1
Modus ponens is a rule of inference. When we know that P implies Q and we also know P, we may conclude Q.

## unit4 p2
In first order logic the universal quantifier is written as an upside-down A. It states that a property holds for every object in the domain.

## unit5 p1
Goal stack planning keeps goals on a stack. To reach a goal it picks an action, then pushes the conditions that action needs as new sub goals and solves them first.

## unit5 p2
A partial order plan only fixes the order of actions that depend on each other. Actions that are independent can be left unordered.