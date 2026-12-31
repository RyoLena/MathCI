# 速度更新
假设: dt > 0；rate_max > 0
w_next = clip(request, w-rate_max*dt, w+rate_max*dt)
