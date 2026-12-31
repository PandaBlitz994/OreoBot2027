from pybricks.hubs import PrimeHub
from pybricks.parameters import Icon
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from pybricks.tools import hub_menu
import math

hub = PrimeHub()


left_arm_motor = Motor(Port.A)
right_arm_motor = Motor(Port.B)
left_wheel_motor = Motor(Port.C, Direction.COUNTERCLOCKWISE)
right_wheel_motor = Motor(Port.D)
map_color_sensor = ColorSensor(Port.E)
arm_color_sensor = ColorSensor(Port.F)


# Color.BLACK = Color(220, 7, 15)
# Color.WHITE = Color(0, 0, 100)
# Color.RED = Color(352, 91, 78)
# Color.YELLOW = Color(51, 70, 98)
# Color.BLUE = Color(216, 87, 62)


# arm_color_sensor.detectable_colors([Color.BLACK, Color.WHITE, Color.RED, Color.YELLOW, Color.BLUE, Color.GRAY])


chassis = DriveBase(
    left_motor=left_wheel_motor,
    right_motor=right_wheel_motor,
    wheel_diameter=62.4,
    axle_track=96,
)


chassis.use_gyro(True)
chassis.settings(700)


def reset():
    global skip_done
    print(arm_color_sensor.color())
    print(arm_color_sensor.hsv())
    # This function uses the arm color sensor to automatically start its run.
    # Reset the heading of the robot.
    hub.imu.reset_heading(0)
    right_arm_motor.stop()
    left_arm_motor.stop()


def turn_time(time, turn_rate):
    chassis.drive(0, turn_rate)
    wait(time)
    chassis.stop()


def drive_time(speed, time, turn_rate: int = 0):
    chassis.drive(speed, turn_rate)
    wait(time)
    chassis.stop()


def turn_to(
    angle, margain_of_error: int = 1, vel_margain: int = 1, max_time: int = 3000
):
    bias_p = 4
    bias_d = 0.5
    bias_const = 14

    last_error = ((angle - hub.imu.heading() + 180) % 360) - 180
    time = StopWatch()
    last_time = time.time(1)
    error = last_error
    while (
        error > margain_of_error
        or hub.imu.angular_velocity() > 1
        and time.time() < max_time
    ):
        error = ((angle - hub.imu.heading() + 180) % 360) - 180
        current_time = time.time()
        time_diff = last_time - current_time
        time_diff = 0.01 if time_diff == 0 else time_diff
        d_error = (last_error - error) / time_diff
        float
        turn_rate = d_error * bias_d + error * bias_p
        if turn_rate > 0:
            turn_rate += bias_const
        else:
            turn_rate -= bias_const

        last_time = time
        last_error = error
        chassis.drive(0, turn_rate)


def drive_pid_time(
    speed,
    time,
    angle: float = hub.imu.heading(),
    margain_of_error: int = 1,
    vel_margain: int = 1,
):
    bias_p = 4
    bias_d = 0.5
    bias_const = 14

    last_error = ((angle - hub.imu.heading() + 180) % 360) - 180
    time = StopWatch()
    last_time = time.time()
    error = last_error
    while (
        error > margain_of_error
        or hub.imu.angular_velocity() > 1
        and time.time() > time
    ):
        error = ((angle - hub.imu.heading() + 180) % 360) - 180
        current_time = time.time()
        time_diff = last_time - current_time
        time_diff = 0.0001 if time_diff == 0 else time_diff
        d_error = (last_error - error) / time_diff
        turn_rate = d_error * bias_d + error * bias_p
        if turn_rate > 0:
            turn_rate += bias_const
        else:
            turn_rate -= bias_const

        last_time = time
        last_error = error
        chassis.drive(speed, turn_rate)


def drive_to_color(speed, color):
    chassis.drive(speed, 0)
    while map_color_sensor.color != color(True):
        print(map_color_sensor.color(True))
    chassis.stop()


def drive_to_black(speed):
    chassis.drive(speed, 0)
    while map_color_sensor.reflection() > 14:
        print(map_color_sensor.reflection())
    chassis.stop()


def drive_to_blue(speed):
    chassis.drive(speed, 0)
    onBlue = False
    while not onBlue:
        print(map_color_sensor.hsv(True))
        if (
            190 < map_color_sensor.hsv(True).h < 210
            and 55 < map_color_sensor.hsv(True).s < 70
            and 70 < map_color_sensor.hsv(True).v < 90
        ):
            onBlue = True

def blue_run():
    # leaf_relative_positions = [-10, -60, -72]
    # log = []
    # left_arm_motor.reset_angle(-175)
    # def smart_snatch(direction, check):
    #     isTrapped=False
    #     left_arm_motor.run(150*direction)
    #     time = StopWatch()
    #     time.reset(); time.resume()
    #     while not isTrapped:
    #         current_load=left_arm_motor.load()
    #         print(current_load)
    #         if time.time() > 600:
    #             isTrapped=True
    #             log.append("Empty | Halted due to time")
    #             left_arm_motor.brake()
    #             return False
    #         if abs(current_load)>=27 and check:
    #             isTrapped=True
    #             log.append("Trapped | Halted due to load "+ str(current_load))
    #             left_arm_motor.brake()
    #             return True
    
    chassis.settings(straight_acceleration=175)
    drive_time(350, 3750)
    right_arm_motor.run_time(1250, 1500)
    right_arm_motor.run_time(-1750, 2000)
    # chassis.straight(-300, then=Stop.BRAKE)
    # left_arm_motor.run_target(300, leaf_relative_positions[0], wait=False)
    # chassis.straight(500)
    # trapped = smart_snatch(1, True)
    # if trapped:
    #     left_arm_motor.run_target(-300, leaf_relative_positions[0])
    #     chassis.straight(-150, wait=False)
    #     left_arm_motor.run_target(-300, leaf_relative_positions[1])
    #     drive_time(300, 1000)
    #     smart_snatch(-1, False)
    #     # chassis.straight(-150, wait=False)
    #     # left_arm_motor.run_target(-300, leaf_relative_positions[1])
    #     # drive_time(300, 1000)
    #     # smart_snatch(-1)
    # else:
    #     chassis.straight(-150)
    #     left_arm_motor.run_target(-300, leaf_relative_positions[2])
    #     drive_time(300, 1000)
    #     trapped = smart_snatch(1, True)
    #     if trapped:
    #         chassis.straight(-150, wait=False)
    #         left_arm_motor.run_target(300, leaf_relative_positions[2])
    #         drive_time(300, 1000)
    #         smart_snatch(-1, False)
    # print(log)
    chassis.drive(-1500, turn_rate=0)
    wait(10000)

def green_run():
    hub.imu.reset_heading(0)
    chassis.settings(300, 300, 90, 90)
    chassis.arc(650, 75)
    chassis.turn(0, absolute=True)
    chassis.settings(250, 300, 90)
    drive_time(200, 1500)
    chassis.straight(-65)
    chassis.turn(0, absolute=True)
    chassis.straight(70)
    chassis.straight(-65)
    chassis.turn(0, absolute=True)
    chassis.straight(70)
    chassis.straight(-65)
    right_arm_motor.run_time(200, 1000)
    chassis.turn(40, absolute=True)
    chassis.settings(800)
    right_arm_motor.run_time(-200, 1000, wait=False)
    chassis.straight(-2000)


def red_run():
    menu = hub_menu("S", ">", "X")
    while hub!="X":
        if menu=="S":
            drive_time(-200, 2550)
            chassis.settings(400)
            chassis.straight(100)
            chassis.settings(250)
            chassis.arc(-350, 90)
            chassis.settings(straight_acceleration=300)
            chassis.straight(500)
            left_arm_motor.run_time(2000, 1500, wait=False)
            chassis.straight(-1000)
        elif menu==">":
            left_wheel_motor.dc(50); right_wheel_motor.dc(50)
            hub.imu.reset_heading(0)
            right_arm_motor.reset_angle(0)
            drive_time(175, 2300)
            drive_time(125, 500)
            #gabula
            #gva p sadh                                 
            right_arm_motor.run_target(300, -350)
            right_arm_motor.run(100)
            left_wheel_motor.dc(100); right_wheel_motor.dc(100)
            chassis.straight(-100)
            right_arm_motor.stop()
            right_arm_motor.run_target(400, 0, wait=False)
            # right_arm_motor.reset_angle(-300)
            chassis.turn(45, absolute=True)
            chassis.straight(150)
            drive_to_black(300)
            chassis.settings(200)
            chassis.straight(-50)
            left_arm_motor.run_time(-1200, 2000)
            drive_time(75, 1400)
            chassis.turn(45, absolute=True)
            chassis.settings(700)
            left_arm_motor.run_time(1750, 2000)
            chassis.straight(175)
            chassis.turn(-45)
            right_arm_motor.reset_angle(-140)
            right_arm_motor.run_target(300, -300)
            drive_time(200, 900)
            right_arm_motor.run_time(-475, 1000)
            chassis.straight(-75)
            chassis.turn(45)
            chassis.arc(520, 75)
            exit()
    menu = hub_menu("S", ">", "X")

def black_run():
    chassis.use_gyro(True)
    hub.imu.reset_heading(0)
    chassis.settings(straight_acceleration=200)
    chassis.straight(-550)
    left_arm_motor.run_time(1000, 1500)
    chassis.arc(-150, -80)
    drive_time(-450, 1200)
    left_arm_motor.run_time(-1250, 2000)
    chassis.straight(200)
    chassis.turn(-40, absolute=True)
    chassis.straight(25)
    print(hub.imu.heading())
    chassis.turn(-160, absolute=True)
    print(hub.imu.heading())
    drive_time(200, 2000)
    left_arm_motor.run_time(2000, 1700, wait=False)
    right_arm_motor.run_time(-850, 10000)
    left_arm_motor.run_time(-2100, 1000, wait=False)
    chassis.straight(-100)
    chassis.arc(700, -90)

def white_run():
    pass

def yellow_run():
    drive_time(300, 1500)
    right_arm_motor.run_time(200, 2000)
        # chassis.settings(1000)
        # chassis.straight(-150)
        # chassis.straight(200)
        # chassis.straight(-200)
        # chassis.straight(250)
    chassis.straight(-1000)
    
def run():
    menu = hub_menu("#", "1", "2", "3", "4", "5", "6")
    if menu == "#":
        color = arm_color_sensor.color(True)
        hsv = arm_color_sensor.hsv(True)
        print(color)
        print(hsv)
        hub.light.on(color)
        if color == Color.BLUE:
            blue_run()
        elif color==Color.GREEN:
             green_run()
        elif color == Color.YELLOW:
            yellow_run()
        elif color == Color.RED:
            red_run()
        elif color == Color.NONE:
            black_run()
        # elif color==color.WHITE:
        #     hub.light.on(WHITE)
        #     white_run()
    elif menu == "1":
        blue_run()
    elif menu == "2":
        green_run()
    elif menu == "3":
        red_run()
    elif menu == "4":
        black_run()
    # elif menu == "5":
    #     white_run()

run()
