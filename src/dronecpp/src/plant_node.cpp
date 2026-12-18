#include <chrono>
#include <memory>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using F64 = std_msgs::msg::Float64;

class Simulator : public rclcpp::Node{
public:
    Simulator() : Node("simulator"){
        this->declare_parameter<double>("mass", 1.0);
        this->declare_parameter<double>("frm", 200.0);
        subscription_ = this->create_subscription<F64>("force",  10, [this](const F64::SharedPtr inp) {this->listener_callback(inp);});
        timer_ = this->create_wall_timer(std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::duration<double>(dt)),[this]() {this->timer_callback(); });
        pub_ = this->create_publisher<F64>("height", 10);
        pub2_ = this->create_publisher<F64>("velocity", 10);
        mass = this->get_parameter("mass").as_double();
        frm = this->get_parameter("frm").as_double();}
private:
    void listener_callback(const F64::SharedPtr inp){
        if (inp->data > frm){
            f = frm;}
        else if (inp->data < 0.0){
            f = 0.0;}
        else {
            f = inp->data;}}
        // RCLCPP_INFO(this->get_logger(), "I heard: %f", inp->data);}
    
    void timer_callback(){
        zv += (za+f/mass)*dt;
        z += zv*dt;
        if (z <= 0.0){
            z = 0.0;
            zv = 0.0;
            if (gr){
                RCLCPP_INFO(this->get_logger(), "Touch the ground");
                gr = false;}}
        else{
            gr = true;}

        msgh.data = this->z;
        pub_->publish(msgh);
        // RCLCPP_INFO(this->get_logger(), "true h: %f", msgh.data);

        msgv.data = this->zv;
        pub2_->publish(msgv);}
        // RCLCPP_INFO(this->get_logger(), "true v: %f", msgv.data);}

    rclcpp::Subscription<F64>::SharedPtr subscription_;
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<F64>::SharedPtr pub_;
    rclcpp::Publisher<F64>::SharedPtr pub2_;

    double dt = 0.01;

    double mass;
    double frm;

    double z = 0.0;
    double zv = 0.0;
    double za = -9.81;
    double f = 0.0;

    bool gr = true;
    F64 msgh;
    F64 msgv;};

int main(int argc, char ** argv){
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<Simulator>());
    rclcpp::shutdown();
    return 0;}