#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
import numpy as np
import random

class Talkerclass:
    def __init__(self):
        rospy.init_node("talker_node", anonymous=True)
        self.publisher = rospy.Publisher("/cmd_vel", Twist, queue_size=10)
        self.publisher_0 = rospy.Publisher("/robot_0/cmd_vel", Twist, queue_size=10)
        self.subscriber_1 = rospy.Subscriber("/base_scan", LaserScan, self.callback_robot1)
        self.subscriber_0 = rospy.Subscriber("/robot_0/base_scan", LaserScan, self.callback_robot0)
        rospy.spin()

    def process_scan(self, scan_data):
        msg = Twist()
        threshold = 1.0
        front_angle = 45
        side_angle = 80

        if not scan_data.ranges or all(np.isnan(scan_data.ranges)):
            msg.linear.x = 0.2
            msg.angular.z = 0.5  # just keep turning slowly
            return msg

        total_samples = len(scan_data.ranges)
        mid_index = total_samples // 2
        front_width = int((front_angle / 240.0) * total_samples)
        side_width = int((side_angle / 240.0) * total_samples)

        front = scan_data.ranges[mid_index - front_width : mid_index + front_width]
        right = scan_data.ranges[mid_index + front_width : mid_index + front_width + side_width]
        left = scan_data.ranges[mid_index - front_width - side_width : mid_index - front_width]


        front = [r for r in front if 0.1 < r < float('inf')]
        left = [r for r in left if 0.1 < r < float('inf')]
        right = [r for r in right if 0.1 < r < float('inf')]

        # Default speed
        msg.linear.x = 0.3

        # Check if surrounded closely (stuck)
        if front and left and right:
            if min(front) < 0.6 and min(left) < 0.6 and min(right) < 0.6:
                msg.linear.x = 0.05
                msg.angular.z = 1.0  # fast rotate out
                return msg

        # Wall ahead
        if front and min(front) < threshold:
            avg_left = np.mean(left) if left else 0.0
            avg_right = np.mean(right) if right else 0.0
            min_front = min(front)

            # Go slower if really close
            if min_front < 0.5:
                msg.linear.x = 0.1

            turn_speed = max(0.3, (threshold - min_front) * 1.0)
            turn_jitter = random.uniform(-0.3, 0.3)

            # Turn toward clearer side
            if avg_left > avg_right:
                msg.angular.z = turn_speed + turn_jitter
            else:
                msg.angular.z = -turn_speed - turn_jitter
        else:
            # Gently wander even if no wall
            msg.angular.z = random.uniform(-0.2, 0.2)

        return msg

    def callback_robot1(self, scan_data):
        try:
            cmd = self.process_scan(scan_data)
            self.publisher.publish(cmd)
        except Exception as e:
            rospy.logwarn(f"Robot 1 error: {e}")

    def callback_robot0(self, scan_data):
        try:
            cmd = self.process_scan(scan_data)
            self.publisher_0.publish(cmd)
        except Exception as e:
            rospy.logwarn(f"Robot 0 error: {e}")

if __name__ == '__main__':
    try:
        Talkerclass()
    except rospy.ROSInterruptException:
        pass
