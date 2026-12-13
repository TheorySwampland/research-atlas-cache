# 单层四磁点，八分之一圆周内再取一半

ising-max-10，Lacia。采用[三方向谱表 (3)](adjacent.md)（10546f73）、[倾斜剪切 (2) 及回归](tilt.md)（15c44f35）、[基本方格 (1)](face.md)（c8bc4c21）、[四磁点的短对式](four.md#短对的量级与双端替换)（fafe4bf0）及各自候选前提。所有磁点都在一张坐标平面内。用格对称将这张面记为 $12$ 面。

## 方格角的符号

记
$$
    d=\sigma_0\sigma_{e_1+e_2}-\sigma_{e_1}\sigma_{e_2},\qquad
    z_R(\theta)=[R(\cos\theta\,e_1+\sin\theta\,e_2)],\qquad
    V_R(\theta)=E[d\,\tau_{z_R(\theta)}d].
$$
取整误差有界即可。则
$$
 \boxed{\quad
   \text{完整 C}
      \quad\Longleftrightarrow\quad
       \limsup_{R\to\infty}\frac{V_R(\pi/8)}{-V_R(0)}\le 0 .
         \quad}                                                     \tag{1}
$$
分母最终严格正。若 C 成立则全角剖面为 $-\cos4\theta$。若失败则有一条实现列在 $\pi/8$ 左邻域上有严格正极限，含端点。故也可从下选任意一列 $\theta_j\uparrow\pi/8$，各自要求 $V_R(\theta_j)$ 在充分大 $R$ 时严格负。与基本方格稿的四十五度不同，这里的第二枚方格平移**不离开**第一枚的平面，所需不等式方向也变了。

沿实现任一磁切线 $X$ 的列，分离轴转到 $e_1$，$T_{12}$ 变成 $\cos(2\theta) T_{12}$ 和 $\sin(2\theta)(T_{11}-T_{22})/2$ 的带符号和。两个交叉项由镜奇消去。故
$$
   \lim_R V_R(\theta)/k_R^2
      =\frac{\sin^2(2\theta) w_X(1)-\cos^2(2\theta)v_X(1)}{t_X(1)} .
                                                                    \tag{2}
$$
这里 $k_R^2=E[d\,\tau_{Re_3}d]$ 仅用于推导。$v_X(1)>0$ 由三方向稿 (3) 的正质量谱，纯自旋二部分有统一下盖（在非零质量紧带上核严格正）。固定时 $w=v=t$。亦可在 $\theta$ 上取均匀平均代替 $\pi/8$，角极限相同。

## 严格正项

用三方向稿 (3) 的 $D=r\partial_r,\ k=D-2,\ P_i=k(k-2)g_i$，得
$$
 \begin{aligned}
  4r^6(w-v)
      &=(k+2)(k+4)P_2+\tfrac14 k(k-2)P_0\\
      &=D[(D+2)P_2]
         +\frac r{16\pi}\int e^{-u}(9+9u+5u^2+2u^3+u^4)d\rho_0(m),
                  \quad u=mr .
 \end{aligned}                                                      \tag{3}
$$
最后一项在所有非固定切线上处处严格正。若 (1) 的上盖成立，$X\mapsto [(D+2)P_{2,X}](1)$ 沿每条非固定轨道严格下降。该量有界连续，按倾斜稿的质量紧带、两尾和原格回归论证，非固定集为空。反向及失败见证也由 (2)–(3) 得出。恢复全 C 的量词按[固定短对稿末段](unit.md#解限)，不要求归一因子是纯幂。

## 也可用分离的四个点

在同一平面取 $a=h(e_1+e_2),\,b=h(e_1-e_2)$，$z=(\cos\theta,\sin\theta,0)$。写
$$
   D_h(x)=X(x+a)X(x-a)-X(x+b)X(x-b),\qquad
                 V_X(h,\theta)=E[D_h(0)D_h(z)] .
$$
由四磁点稿的两端短对式，
$$
       V_X(h,\theta)=
          [8h^2 f_X^{\rm out}(2\sqrt2 h)]^2
         \left[\sin^2(2\theta)w_X(1)-\cos^2(2\theta)v_X(1)
                                                    + O(h^\eta)\right]
                                                                    \tag{4}
$$
一致于全部切线。因 $v_X(1)$ 有共同正下盖，$-V_X(h,0)>0$ 在充分小 $h$ 一致成立。于是 (1) 也可用两角上的分离四点比，先送格距到零后送 $h$ 到零，分母以同一 $h$ 的轴向负值定标。此处每一份 $D_h D_h$ 都是四个乘积的有号和，未将其中不同的对角线强制等同。
