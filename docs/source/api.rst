Python API
==========

This page is generated from the docstrings in the source code.

The most common functions can be imported straight from the package:

.. code-block:: python

   from celestial_rhapsody import load_system, simulate, animate

Reading input
-------------

.. automodule:: celestial_rhapsody.config
   :members: load_system, System, system_from_dict, read_config

Simulation
----------

.. automodule:: celestial_rhapsody.solvers
   :members: simulate, Trajectory, accelerations, total_energy, euler_step, rk2_step, rk4_step

Animation
---------

.. automodule:: celestial_rhapsody.animation
   :members: animate
