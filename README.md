# Planar Arm Forward Kinematics (ROS 2)

This ROS 2 package implements the forward kinematics for a 2-DOF planar robotic arm. It includes a joint state publisher that simulates motion and an FK solver that calculates and broadcasts the transformations (TF) for the arm links.

## 🌟 Features
- **Joint State Publisher**: Generates synthetic sinusoidal motion for two joints (`joint_1` and `joint_2`).
- **FK Solver**: Computes forward kinematics and broadcasts TF frames for `base_link`, `joint_1`, `joint_2`, and `end_effector`.
- **Configurable Parameters**: Link lengths ($L_1$ and $L_2$) are easily adjustable via a YAML configuration file.
- **Launch System**: A single command to start the entire simulation environment.

## 📋 Prerequisites
- **ROS 2** (Humble, Iron, or Jazzy)
- **Python 3**
- Standard ROS 2 libraries: `rclpy`, `tf2_ros`, `geometry_msgs`, `sensor_msgs`

## 🛠️ Installation

1. **Clone the repository** into your ROS 2 workspace:
   ```bash
   cd ~/ros2_ws/src
   # Clone this repo if it's hosted, or copy the folder
   ```

2. **Install dependencies**:
   ```bash
   cd ~/ros2_ws
   rosdep install -i --from-path src --rosdistro humble -y
   ```

3. **Build the package**:
   ```bash
   colcon build --packages-select planer_arm
   ```

4. **Source the workspace**:
   ```bash
   source install/setup.bash
   ```

## 🚀 Usage

### Run the Package
Launch both the publisher and the solver using the provided launch file:
```bash
ros2 launch planer_arm arm_launch.py
```

### Visualization
To visualize the arm's motion in **RViz2**:

![RViz Visualization](assets/rviz_visualization.png)

1. Open a new terminal and run:
   ```bash
   rviz2
   ```
2. In the RViz2 window:
   - Set **Fixed Frame** to `base_link`.
   - Click **Add** (bottom left).
   - Select **TF**.
   - Watch the frames `joint_1`, `joint_2`, and `end_effector` move dynamically!

## ⚙️ Configuration
You can modify the link lengths in the `config/arm.YAML` file without rebuilding the package:
```yaml
fk_solver:
    ros__parameters:
        l1 : 1.0  # Length of the first link
        l2 : 0.7  # Length of the second link
```

## 📂 Package Structure
- `planer_arm/`: Python source files for the nodes.
- `launch/`: ROS 2 launch files.
- `config/`: YAML configuration files for parameters.
- `package.xml`: Package metadata and dependency declarations.
- `setup.py`: Installation and entry point definitions.

## 📄 License
Specify your license here (e.g., Apache-2.0).

---
*Created as part of a Robotics Kinematics project.*
