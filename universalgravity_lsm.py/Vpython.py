from vpython import *
import math

scene = canvas(title="3D 🛰️👾🌑",width =1500, height =1000,background = color.black)

light_blue = color.blue + color.white
gold_color = vec(0.75, 0.55, 0.1)
sun_color =vec(1.0, 0.65, 0.1)
moon_color = vec(0.75, 0.75, 0.75)

sun = sphere(pos = vec(0,0,0),radius = 2,color = sun_color ,emissive = True)
earth = sphere(pos =vec(10,0,0) , radius = 0.5, color = color.blue , make_trail = True,trail_color= light_blue,trail_radius = 0.01,retain = 70)
Mercury = sphere(pos = vec(3,0,0), radius = 0.2, color = color.gray(0.5), make_trail = True, trail_color = color.gray(0.5), trail_radius = 0.01, retain = 20)
Venus = sphere(pos = vec(7,0,0), radius = 0.45, color = gold_color,shininess =1, make_trail = True, trail_color = gold_color, trail_radius = 0.01, retain = 65)
moon = sphere(pos = earth.pos + vec(1.2,0,0), radius = 0.1, color = moon_color, make_trail = True, trail_color = moon_color, trail_radius = 0.01, retain = 5)


G= 1
Sun_M= 1000
Earth_M = 100
E_r = 10
M_r = 3
V_r = 7
m_r = 1.2

Ev_orbit = math.sqrt(G*Sun_M/E_r)
earth.velocity = vec(0,0,Ev_orbit)

dt = 0.008#우주전체 시간이 흘러가는 속도
#---------------------------------------
Mv_orbit = math.sqrt(G*Sun_M/M_r)
Mercury.velocity = vec(0,0,Mv_orbit)
#---------------------------------------
Vv_orbit = math.sqrt(G*Sun_M/V_r)
Venus.velocity = vec(0,0,Vv_orbit)
#---------------------------------------
v_sun_pull = math.sqrt(G * Sun_M / (E_r + m_r))
mv_orbit = math.sqrt(G*Earth_M/m_r)
moon.velocity = vec(0,0,v_sun_pull + mv_orbit)

while True:
    rate(100)

    Er_vec = earth.pos - sun.pos
    Er_mag = Er_vec.mag
    Er_hat = Er_vec.hat

    EF_grav= -(G*Sun_M*1)/(Er_mag**2)*Er_hat

    earth.velocity += EF_grav *dt
    earth.pos += earth.velocity * dt
    #---------------------------------------
    Mr_vec = Mercury.pos - sun.pos
    Mr_mag = Mr_vec.mag
    Mr_hat = Mr_vec.hat

    MF_grav = -(G*Sun_M*1)/(Mr_mag**2)*Mr_hat

    Mercury.velocity += MF_grav *dt
    Mercury.pos += Mercury.velocity * dt
    #---------------------------------------
    Vr_vec = Venus.pos - sun.pos
    Vr_mag = Vr_vec.mag
    Vr_hat = Vr_vec.hat

    VF_grav = -(G*Sun_M*1)/(Vr_mag**2)*Vr_hat

    Venus.velocity += VF_grav *dt
    Venus.pos += Venus.velocity * dt
    #---------------------------------------
    mr_vec = moon.pos - earth.pos
    mr_mag = mr_vec.mag
    mr_hat = mr_vec.hat

    msun_vec = moon.pos - sun.pos
    msun_mag = msun_vec.mag
    msun_hat = msun_vec.hat

    moon.acceleration = -(G * Earth_M) / (mr_mag**2) * mr_hat - (G * Sun_M) / (msun_mag**2) * msun_hat

    moon.velocity += moon.acceleration *dt
    moon.pos += moon.velocity * dt