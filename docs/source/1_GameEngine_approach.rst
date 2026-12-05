2D Game Engine Approach
=======================

Application Class
-----------------

It creates a base class for the entire game engine.
It contains important methods such as 

``Run()``
It will open the window.
Creates a time loop and take care about FPS

``Render()``
Render the main content in the sf::RenderWindow

``Tick()``
based on the FPS it will call the updates of the game.