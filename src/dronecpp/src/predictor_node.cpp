#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using F64 = std_msgs::msg::Float64;

class Predictor : public rclcpp::Node{
public:
    Predictor() : Node("predictor_node"){
        this->declare_parameter<double>("mass", 1.0);
        sub_ = this->create_subscription<std_msgs::msg::Float64>("sensor_height",  10, [this](const std_msgs::msg::Float64::SharedPtr inp) {this->listener_callback(inp);});
        sub2_ = this->create_subscription<std_msgs::msg::Float64>("sensor_velocity",  10, [this](const std_msgs::msg::Float64::SharedPtr inp) {this->listener_callback_2(inp);});
        sub3_ = this->create_subscription<std_msgs::msg::Float64>("force",  10, [this](const std_msgs::msg::Float64::SharedPtr inp) {this->listener_callback_3(inp);});
        timer_ = this->create_wall_timer(std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::duration<double>(dt)),[this]() {this->timer_callback();});
        pub_ = this->create_publisher<F64>("estimate_height", 10);
        pub2_ = this->create_publisher<F64>("estimate_velocity", 10);
        mass = this->get_parameter("mass").as_double();}
private:
    void listener_callback(const std_msgs::msg::Float64::SharedPtr inp){
        h = (1.0-alpha)*h + alpha*(inp->data);}

    void listener_callback_2(const std_msgs::msg::Float64::SharedPtr inp){
        v = (1.0-beta)*v + beta*(inp->data);}
    
    void listener_callback_3(const std_msgs::msg::Float64::SharedPtr inp){
        f = inp->data;}
    
    void timer_callback(){
        v += (g+f/mass)*dt;
        h += v*dt;
        h = (h <= 0.0) ? 0.0 : h;
        v = (h <= 0.0) ? 0.0 : v;
        msgh.data = h;
        pub_->publish(msgh);
        // RCLCPP_INFO(this->get_logger(), "true h: %f", h);
        msgv.data = v;
        pub2_->publish(msgv);}
        // RCLCPP_INFO(this->get_logger(), "true v: %f", v);}
    
    rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr sub_;
    rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr sub2_;
    rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr sub3_;
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<F64>::SharedPtr pub_;
    rclcpp::Publisher<F64>::SharedPtr pub2_;

    double dt = 0.01;
    double h = 0.0;
    double v = 0.0;
    double mass;
    double g = -9.81;
    double f = 0.0;

    double alpha = 0.2;
    double beta = 0.05;
    
    F64 msgh;
    F64 msgv;};

int main(int argc, char ** argv){
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<Predictor>());
    rclcpp::shutdown();
    return 0;}