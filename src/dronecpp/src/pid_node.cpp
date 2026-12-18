#include <chrono>
#include <memory>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using namespace std::chrono_literals;
using F64 = std_msgs::msg::Float64;

class SimplePublisher : public rclcpp::Node{
public:
    SimplePublisher() : Node("pid_node"), counter_(0){
        publisher_ = this->create_publisher<std_msgs::msg::Float64>("cpp_float", 10);
        timer_ = this->create_wall_timer(500ms,  [this]() { this->timer_callback(); });}

private:
    void timer_callback(){
        auto msg = std_msgs::msg::Float64();
        msg.data = static_cast<double>(counter_);
        publisher_->publish(msg);
        RCLCPP_INFO(this->get_logger(), "Publishing: %f", msg.data);
        counter_++;}

    rclcpp::Publisher<std_msgs::msg::Float64>::SharedPtr publisher_;
    rclcpp::TimerBase::SharedPtr timer_;
    size_t counter_;};

int main(int argc, char ** argv){
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<SimplePublisher>());
    rclcpp::shutdown();
    return 0;}