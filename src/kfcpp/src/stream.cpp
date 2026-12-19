#include <memory>
#include <random>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using F64 = std_msgs::msg::Float64;

class Stream : public rclcpp::Node{
public:
    Stream() : Node("stream"){
        timer_ = this->create_wall_timer(std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::duration<double>(dt)),[this]() {this->timer_callback();});
        pub_ = this->create_publisher<F64>("h", 10);
        pub2_ = this->create_publisher<F64>("v", 10);
    }
private:
    void timer_callback(){
        h += v*dt;
        h += normal_(rng_)*std::abs(h)*0.01;
        v += normal_(rng_)*std::abs(v)*0.01;

        double sigma_h = 0.1 + std::abs(h) * 0.02;
        mh = h + normal_(rng_) * sigma_h;
        msgh.data = mh;
        pub_->publish(msgh);
        RCLCPP_INFO(this->get_logger(), "true h: %f", h);

        double sigma_v = 0.1 + std::abs(v) * 0.02;
        mv = v + normal_(rng_) * sigma_v;
        msgv.data = mv;
        pub2_->publish(msgv);
        RCLCPP_INFO(this->get_logger(), "true v: %f", v);
    }
    std::mt19937 rng_{std::random_device{}()};
    std::normal_distribution<double> normal_{0.0, 1.0};
    rclcpp::TimerBase::SharedPtr timer_;
    rclcpp::Publisher<F64>::SharedPtr pub_;
    rclcpp::Publisher<F64>::SharedPtr pub2_;
    double dt = 0.2;
    double h = 0.0;
    double v = 1.0;
    double mh;
    double mv;
    F64 msgh;
    F64 msgv;
};

int main(int argc, char ** argv){
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<Stream>());
    rclcpp::shutdown();
    return 0;
}