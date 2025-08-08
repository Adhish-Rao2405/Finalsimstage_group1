define laser ranger(
  sensor(
    range [0.0 5.6]
    fov 240
    samples 240
  )
  color "blue"
  size [0.06 0.06 0.06 0.06]
)

define simple_robot position(
  odom_error [0.03 0.03 0.00 0.05]
  localization "odom"
  size [1.0 0.4 0.4]
  gui_nose 1
  drive "diff"

 # Main body block
  block(
    points 4
    point[0] [-0.30 -0.10]
    point[1] [ 0.30 -0.10]
    point[2] [ 0.30  0.10]
    point[3] [-0.30  0.10]
    z [0.0 0.2]
    color "gray"
  )

  # Front wedge (arrowhead)
  block(
    points 3
    point[0] [0.30 -0.10]
    point[1] [0.45  0.0]
    point[2] [0.30  0.10]
    z [0.0 0.2]
    color "darkgray"
  )

  # Rear bumper block
  block(
    points 4
    point[0] [-0.35 -0.07]
    point[1] [-0.30 -0.07]
    point[2] [-0.30  0.07]
    point[3] [-0.35  0.07]
    z [0.0 0.15]
    color "black"
  )


  # Laser scanner
   laser(pose [0.23 0.0 0.05 0.0])  
)
