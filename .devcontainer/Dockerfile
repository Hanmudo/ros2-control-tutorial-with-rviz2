FROM ros:jazzy

# Install basic tools
RUN apt-get update && apt-get install -y \
    curl \
    git \
    python3-pip \
    ros-jazzy-rviz2 \
    ros-jazzy-ros2-control ros-jazzy-ros2-controllers \
    ros-jazzy-gz-ros2-control ros-jazzy-ros-gz \
    && rm -rf /var/lib/apt/lists/*

# Source ROS2 setup
SHELL ["/bin/bash", "-c"]
RUN echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc