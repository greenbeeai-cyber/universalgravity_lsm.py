from vpython import *
import math

# 1. 캔버스 및 화면 설정
scene = canvas(title="3D 완벽한 원운동 태양계", width=1500, height=1000, background=color.black)
scene.ambient = vec(0, 0, 0) 

# 2. 색상 설정
light_blue = color.blue + color.white
gold_color = vec(0.75, 0.55, 0.1)
sun_color = vec(1.0, 0.65, 0.1)
moon_color = vec(0.75, 0.75, 0.75)

# 3. 천체 객체 생성
sun = sphere(pos=vec(0,0,0), radius=2, color=sun_color, emissive=True)
Mercury = sphere(pos=vec(3,0,0), radius=0.2, color=color.gray(0.5), make_trail=True, trail_color=color.gray(0.5), trail_radius=0.01, retain=30)
Venus = sphere(pos=vec(7,0,0), radius=0.45, color=gold_color, shininess=0, make_trail=True, trail_color=gold_color, trail_radius=0.01, retain=65)
earth = sphere(pos=vec(10,0,0), radius=0.5, color=color.blue, make_trail=True, trail_color=light_blue, trail_radius=0.01, retain=90)

# 🌕 달 생성
moon = sphere(pos=earth.pos + vec(1.2,0,0), radius=0.1, color=moon_color, make_trail=True, trail_color=moon_color, trail_radius=0.01, retain=40)

# 4. 공전 반지름(r) 및 회전 각도(theta) 초기화
M_r = 3
V_r = 7
E_r = 10
m_r = 1.2  # 지구와 달의 거리

# 각 천체의 시작 각도 (라디안)
theta_M = 0
theta_V = 0
theta_E = 0
theta_m = 0

# 5. 각 속도(omega) 설정 - 값이 클수록 빨라집니다 (속도가 항상 일정함)
omega_M = 0.04    # 수성 공전 속도 (가장 빠름)
omega_V = 0.02    # 금성 공전 속도
omega_E = 0.01    # 지구 공전 속도
omega_m = 0.08    # 달의 지구 주위 공전 속도

# 6. 애니메이션 루프 (중력 공식 대신 삼각함수 좌표 대입)
while True:
    rate(100) # 1초에 100번 루프 실행

    # 1) 각도 업데이트
    theta_M += omega_M
    theta_V += omega_V
    theta_E += omega_E
    theta_m += omega_m

    # 2) 수성 위치 계산 (태양 중심 원운동)
    Mercury.pos.x = M_r * cos(theta_M)
    Mercury.pos.z = M_r * sin(theta_M)

    # 3) 금성 위치 계산 (태양 중심 원운동)
    Venus.pos.x = V_r * cos(theta_V)
    Venus.pos.z = V_r * sin(theta_V)

    # 4) 지구 위치 계산 (태양 중심 원운동)
    earth.pos.x = E_r * cos(theta_E)
    earth.pos.z = E_r * sin(theta_E)

    # 5) 달 위치 계산 (지구의 현재 위치를 기준으로 원운동 수행!)
    moon.pos.x = earth.pos.x + m_r * cos(theta_m)
    moon.pos.z = earth.pos.z + m_r * sin(theta_m)
    moon.pos.y = earth.pos.y  # 평면 유지를 위해 y축 동기화
