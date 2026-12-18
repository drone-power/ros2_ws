#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using F64 = std_msgs::msg::Float64;

class SimpleSubscriber : public rclcpp::Node{
public:
    SimpleSubscriber() : Node("sensor_node"){
        sub_ = this->create_subscription<std_msgs::msg::Float64>("height",  10, [this](const std_msgs::msg::Float64::SharedPtr msg) {this->listener_callback(msg);});
        sub2_ = this->create_subscription<std_msgs::msg::Float64>("velocity",  10, [this](const std_msgs::msg::Float64::SharedPtr msg) {this->listener_callback_2(msg);});
        timer_ = this->create_wall_timer(std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::duration<double>(dt)),[this]() {this->timer_callback(); });}
private:
    void listener_callback(const std_msgs::msg::Float64::SharedPtr msg){
        RCLCPP_INFO(this->get_logger(), "I heard: %f", msg->data);}

    void listener_callback_2(const std_msgs::msg::Float64::SharedPtr msg){
        RCLCPP_INFO(this->get_logger(), "I heard: %f", msg->data);}
    
    void timer_callback(){
        
    }
    
    rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr sub_;
    rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr sub2_;
    rclcpp::TimerBase::SharedPtr timer_;

    double dt = 0.2;};

int main(int argc, char ** argv){
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<SimpleSubscriber>());
    rclcpp::shutdown();
    return 0;}