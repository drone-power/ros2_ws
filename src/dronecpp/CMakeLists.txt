cmake_minimum_required(VERSION 3.8)
project(dronecpp)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)

add_executable(pid_node src/pid_node.cpp)
ament_target_dependencies(pid_node rclcpp std_msgs)
add_executable(sensor_node src/sensor_node.cpp)
ament_target_dependencies(sensor_node rclcpp std_msgs)
add_executable(plant_node src/plant_node.cpp)
ament_target_dependencies(plant_node rclcpp std_msgs)
add_executable(predictor_node src/predictor_node.cpp)
ament_target_dependencies(predictor_node rclcpp std_msgs)

install(TARGETS
  pid_node
  sensor_node
  plant_node
  predictor_node
  DESTINATION lib/${PROJECT_NAME}
)

# блок тестов можно оставить, но если сборка ругается на ament_lint_auto —
# закомментируй его целиком
if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()