#include <memory>
#include <random>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using F64 = std_msgs::msg::Float64;

class Sensor : public rclcpp::Node{
public:
    Sensor() : Node("sensor_node"){
        sub_ = this->create_subscription<std_msgs::msg::Float64>("height",  10, [this](const std_msgs::msg::Float64::SharedPtr inp) {this->listener_callback(inp);});
        sub2_ = this->create_subscription<std_msgs::msg::Float64>("velocity",  10, [this](const std_msgs::msg::Float64::SharedPtr inp) {this->listener_callback_2(inp);});
        timer_ = this->create_wall_timer(std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::duration<double>(dt)),[this]() {this->timer_callback(); });
        pub_ = this->create_publisher<F64>("sensor_height", 10);
        pub2_ = this->create_publisher<F64>("sensor_velocity", 10);}
private:
    void listener_callback(const std_msgs::msg::Float64::SharedPtr inp){
        h = inp->data;}

    void listener_callback_2(const std_msgs::msg::Float64::SharedPtr inp){
        v = inp->data;}
    
    void timer_callback(){
        double sigma_h = 0.1 + std::abs(h) * 0.02;
        double mh = h + normal_(rng_) * sigma_h;
        msgh.data = mh;
        pub_->publish(msgh);
        RCLCPP_INFO(this->get_logger(), "true h: %f", h);

        double sigma_v = 0.1 + std::abs(v) * 0.02;
        double mv = v + normal_(rng_) * sigma_v;
        msgv.data = mv;
        pub2_->publish(msgv);
        RCLCPP_INFO(this->get_logger(), "true v: %f", v);
    }
    
    rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr sub_;
    rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr sub2_;
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<F64>::SharedPtr pub_;
    rclcpp::Publisher<F64>::SharedPtr pub2_;

    std::mt19937 rng_{std::random_device{}()};
    std::normal_distribution<double> normal_{0.0, 1.0};

    double dt = 0.2;
    double h = 0.0;
    double v = 0.0;
    
    F64 msgh;
    F64 msgv;};

int main(int argc, char ** argv){
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<Sensor>());
    rclcpp::shutdown();
    return 0;}