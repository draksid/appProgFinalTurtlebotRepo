To run code download ROS2 Humble and Gazebo Classic (I know they are incompatible, but the Turtlebot3 tutorials runs on classic)

Next, follow the Turtlebot3 tutorials to download the Turtlebot3 simulations

Then add the files in this repo to the Turtlebot3 simulation


To run:

colcon build --packages-select turtlebot3_simulations && source install/setup.bash && ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

To see camera: 

ros2 run image_tools showimage --ros-args -r image:=/depth_camera/depth/image_raw
