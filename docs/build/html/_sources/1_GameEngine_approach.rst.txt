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
Render the main content in the sf::RenderWindow.

``Tick()``
based on the FPS it will call the updates of the game.

.. uml::

   @startuml

   class Application {
       - m_window : RenderWindow
       - m_frameRate : float
       + Run() : void
       + Update() : void
       + Render() : void
   }

   class RenderWindow {
       + Create() : bool
       + Clear() : void
       + Display() : void
   }

   class Game {
       + Initialize() : void
       + Update() : void
   }

   Application *-- RenderWindow
   Application --> Game

   @enduml


.. uml::

    @startjson
    {
    "firstName": "John",
    "lastName": "Smith",
    "isAlive": true,
    "age": 27,
    "address": {
        "streetAddress": "21 2nd Street",
        "city": "New York",
        "state": "NY",
        "postalCode": "10021-3100"
    },
    "phoneNumbers": [
        {
        "type": "home",
        "number": "212 555-1234"
        },
        {
        "type": "office",
        "number": "646 555-4567"
        }
    ],
    "children": [],
    "spouse": null
    }
    @endjson
