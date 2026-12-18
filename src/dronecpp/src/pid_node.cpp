#include <chrono>
#include <memory>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using namespace std::chrono_literals;
using F64 = std_msgs::msg::Float64;

class PID : public rclcpp::Node{
public:
    PID() : Node("pid_node"){
        this->declare_parameter<double>("target", 200.0);
        this->declare_parameter<double>("mass", 1.0);
        this->declare_parameter<double>("frm", 200.0);
        this->declare_parameter<double>("kp", 9.670);
        this->declare_parameter<double>("kd", 4.721);
        this->declare_parameter<double>("kp2", 0.00175);
        this->declare_parameter<double>("kd2", 0.40611);

        publisher_ = this->create_publisher<std_msgs::msg::Float64>("force", 10);
        timer_ = this->create_wall_timer(std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::duration<double>(dt)),  [this]() { this->timer_callback(); });
        sub_ = this->create_subscription<F64>("estimate_height", 10, [this](const F64::SharedPtr inp) {this->listener_callback(inp);});
        sub2_ = this->create_subscription<F64>("estimate_velocity", 10, [this](const F64::SharedPtr inp) {this->listener_callback_2(inp);});
        
        target = this->get_parameter("target").as_double();
        mass = this->get_parameter("mass").as_double();
        kp  = this->get_parameter("kp").as_double();
        kd  = this->get_parameter("kd").as_double();
        kp2 = this->get_parameter("kp2").as_double();
        kd2 = this->get_parameter("kd2").as_double();
        frm = this->get_parameter("frm").as_double();
    }
private:
    void timer_callback(){
        d = target-h;
        fr = kp*d-kd*v+g*mass-kp2*d*d-kd2*v*v;
        if (fr > frm){
            fr = frm;}
        else if (fr < 0.0){
            fr = 0.0;}
        msg.data = fr;
        publisher_->publish(msg);}
        // RCLCPP_INFO(this->get_logger(), "Publishing: %f", msg.data);}

    void listener_callback(const F64::SharedPtr inp){
        h = inp->data;
    }
    void listener_callback_2(const F64::SharedPtr inp){
        v = inp->data;
    }

    rclcpp::Publisher<std_msgs::msg::Float64>::SharedPtr publisher_;
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Subscription<F64>::SharedPtr sub_;
    rclcpp::Subscription<F64>::SharedPtr sub2_;

    double dt = 0.02;
    
    double target;
    double frm;

    double kp;
    double kd;
    double kp2;
    double kd2;

    double h = 0.0;
    double v = 0.0;
    double g = 9.81;
    double mass;
    double fr = 0.0;
    double d;
    F64 msg;};

int main(int argc, char ** argv){
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<PID>());
    rclcpp::shutdown();
    return 0;}