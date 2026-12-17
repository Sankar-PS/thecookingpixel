Mesuring Time
=============

- ``std::chrono`` will be used to time related things in C++
- ``std::chrono::high_resolution_clock::now`` return the current time
- ``std::chrono::duration<double>`` will store the time data return by the Clock

Display the time in understanding format
--------------------------------------------
By default the ``chrono::duration<T>.count()`` time will print the time like 1.132e-06 means 1132/1000000 or
0.000001132, we can convert this into micro seconds like below

.. code-block:: cpp

    using namespace std;

    // declare the timeDuration to store the time in double type
    chrono::duration<double> timeDuration(0);

    // to cast this into microseconds we need to 
    // use the duration_cast template generic method
    chrono::duration_cast<chrono::microseconds>(timeDuration).count()



Calculate the time for processing a code
--------------------------------------------
In the below code we can see that how much time will take to create a container
and add an element into it.

.. code-block:: cpp

    using namespace std;

    // store time
    chrono::duration<double> durInsertTime(0);

    // record the current time
    auto tp1 = chrono::high_resolution_clock::now();

    // Create a container
    vector<int> container;
    // add item in the container
    container.push_back(5);

    // record the time after adding the element
    auto tp2 = chrono::high_resolution_clock::now();
    durInsertTime = (tp2 - tp1);

    cout 
    << " Contains " << container.size() 
    << " elements, took " << chrono::duration_cast<chrono::microseconds>(durInsertTime).count() << " micro seconds" 
    << endl;
