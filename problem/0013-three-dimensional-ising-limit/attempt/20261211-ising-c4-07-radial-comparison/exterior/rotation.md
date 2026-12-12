# 物理时间上的双向鞅给出近似欧氏转动

Lacia，ising-07。沿用[弱局部性 (2)–(3)](boundary.md)的候选前提及其 $V(f)=V_j(f)$、$r=r_j$、$H_i(f)=H_{j,i}(f)$。以下每次在一条实际切线的欧氏整场概率空间内工作，常数可对切线一致。另用 t16y [面旋转 (4)–(6)](../../20261211-scale-rigidity/lacunary/rotate.md)、05 [链式 (1)](../../20261211-ising-c4-05/energy/chain.md)及[锐面分隔 (1)](../../20261211-tangent-uniqueness/fk/sharp.md)。不要求射线传递。

$V_t(f)$ 表用高度 $t$ 的真面迹代替高度零后读同一个函数。定义
$$
       \Phi_r(h)=\int_{\mathbb R} V_t(h_t)\,dt,\qquad
                        h_t(x)=h(x,t).
$$
设 $h$ 实光滑紧支在三维半径 $L$ 的球中。令 $\mathcal U(R)$ 为欧氏旋转在整场空间的作用。对任意旋转 $R$，有
$$
 \boxed{\qquad
       \|\mathcal U(R)\Phi_r(h)-\Phi_r(h\circ R^{-1})\|_2
                          \le C_L\sqrt r\,\|h\|_{L^2(d^3x)} .
               \qquad}                                              \tag{1}
$$
取球心为原点；其它中心作共同平移。无需先有小片的 (3) 纪录上盖。关键是上盖中只付 $h$ 的二次范数，避免对用于二次对偶的整场测试支付微分次数。

## 双向预测梯度

令 $Z=\sum_a c_a e^{iX(g_a)}$，有限和，$g_a$ 为实光滑紧支体窗，$c_a$ 可复。以高度 $t$ 将每项分为下、上两因子 $G_{a,t},F_{a,t}$，其给定该面后的均值是 $v_{a,t},u_{a,t}$，按共同平面坐标书写。置
$$
        J_t Z=\sum_a c_a(v_{a,t}D u_{a,t}-u_{a,t}D v_{a,t}).
$$
则
$$
        \boxed{\qquad \int_{\mathbb R}\|J_t Z\|_{L^2(\mu)}^2dt
                            \le 2\operatorname{Var}Z .\qquad}         \tag{2}
$$
$\mu$ 为记录和水平位置的联合梯度测度。这里的 $J_t Z$ 只在本页表示两份预测的差，与 $J_i$ 表示推进的记号分用。

先核对预测在物理型域中。把上方窗用 $\chi((s-t)/b)$ 乘上一个光滑截断，$\chi$ 在 $[0,1/2]$ 为零，$[1,\infty)$ 为一。去掉宽度 $b$ 的薄层使上因子的二次误差为 $O_g(b)$，由真面磁窗二次上盖及对高度积分。窄一倍与原截断之差在 $t+b/4$ 以上，故其面预测的 $D$ 范数至多 $C b^{-1/2}O_g(b)$，因 $\|D P_{b/4}\|\le C b^{-1/2}$。二幂求和给型收敛，预测的上确界至多一。下方同理。此外在共同平面坐标中 $u_{a,t+b}-u_{a,t}=O_g(b)$ 于二次，只需在同一个正半空间比较窗 $g_a(\cdot,s+t+b)$ 与 $g_a(\cdot,s+t)$。完整指数分解成两半时可用体磁场是连续面迹的高度积分，先对固定体窗以面磨光和二次连续核对。

令 $\mathcal F_t$ 是至 $t$ 为止的整份资料，$M_t=E[Z\mid\mathcal F_t]$，记 $\xi_t$ 为该面记录。$M_{t+b}$ 等于 $\sum c_a G_{a,t+b}u_{a,t+b}(\xi_{t+b})$。将 $G_{a,t+b}$ 换为 $G_{a,t}$，$u_{a,t+b}$ 换为 $u_{a,t}$，总二次误差为 $O_Z(b)$。再作用 $1-E[\cdot\mid\mathcal F_t]$ 并投到 $(\xi_t,\xi_{t+b})$，得到
$$
     \sum_a c_a v_{a,t}(\xi_t)
          [u_{a,t}(\xi_{t+b})-(P_bu_{a,t})(\xi_t)]
$$
且误差仍为 $O_Z(b)$，由给定中面后的上下条件独立。对此向量取二次范数平方除 $2b$，极限为 $\|\sum c_a v_{a,t}D u_{a,t}\|_{L^2(\mu)}^2$。确实对每个交叉项，积分中出现
$$
  \frac1{2b}E\big[v\overline{v'}\{P_b(u\bar u')-(P_bu)(P_b\bar u')\}\big].
$$
用 $(1-P_b)/b$ 的型极限和乘积法则即可，两个一阶差相乘的项趋零，因 $\|(1-P_b)u\|=o(\sqrt b)$ 于型域。所用各个乘积都是有界型域元。于是
$$
  2\left\|\sum c_a v_{a,t}D u_{a,t}\right\|^2
       \le\liminf_{b\downarrow0}\frac{\|M_{t+b}\|^2-\|M_t\|^2}{b}.
$$
以 Fatou 在 $t$ 上积分，右端积分上盖为 $\operatorname{Var} Z$，由单调函数两端之差。反向时间给第二项，再用平方三角上盖即证 (2)。

## 旋转的弱导数

用 $\delta_w$ 记读数支撑按刚体速度 $w$ 移动的导数，常向量方向简写为 $\delta_i,\delta_3$。固定 $i=1$ 或 $2$，令 $w(x,t)=(-te_i,x_i)$。在零面有
$$
  E[V(f)\delta_w Z]-E[V(x_if)\delta_3 Z]
                        =-\int H_i(f)\,J_0 Z\,d\mu .                \tag{3}
$$
按双线性配对书写。确实先令 $g_a$ 均避开零层，上因子移动后的预测为 $-J_i u$，下因子为 $J_i v$，法向平移相应为 $-A u,A v$。对 $V(f)$ 或 $V(x_if)$ 的配对用[面旋转 (4) 前的分部](../../20261211-scale-rigidity/lacunary/rotate.md)，右端即由 $y_i D V(f)-D V(x_if)=H_i(f)$ 给出。$V(f)$ 自身无需有界，按型逼近，配对的另一槽是有界预测乘二次导数。无界位置权用正高度预测的二次位置能量撤去截断。

一般 $g_a$ 先在高度零两面同时作上述截断。左侧按面旋转稿证明，微分截断所得的两项在极限恰好抵消，因上下共享同一真面迹。右侧的各份预测在型域收敛且有共同上确界，$\mu$ 的记录边际对真面律绝对连续，所以乘积在标记二次空间收敛。故 (3) 仍成立。

在高度 $t$，绕该面转轴的向量场为 $w+t e_i$。平移 (3) 后取 $f=h_t$，对 $t$ 积分并将法向平移分部。由 $\tau_x$ 协变，水平项 $E[V_t(h_t)\delta_i Z]=E[V_t(\partial_i h_t)Z]$。于是
$$
  E[\Phi_r(h)\delta_w Z]-E[\Phi_r(x_i\partial_t h-t\partial_i h)Z]
                    =-\int_{\mathbb R}\!\int H_i(h_t)J_t Z\,d\mu\,dt .
                                                                    \tag{4}
$$
$\Phi_r$ 作为窗的线性映射在固定紧集上二次连续，由下段的 (5)。式 (4) 无须给 $V_t$ 的单独轨道作时间求导。

## 按体积平均的误差

在固定 $L$ 下有
$$
  \int\|V(|h_t|)\|^2dt\le C_L\|h\|_{L^2(d^3x)}^2,\qquad
  \int\|H_i(h_t)\|^2dt\le C_L r\,\|h\|_{L^2(d^3x)}^2 .              \tag{5}
$$
确实水平卷积核 $k(z)=\langle h_j^0,h_j^z\rangle$ 采用[弱局部稿](boundary.md)中的点 $h_j^x=q_j v_r^x$，与当前体窗 $h$ 分用。该核非负。以一枚固定大面窗在半径 $4L$ 内恒一测试，[统一上盖 (2)](boundary.md)给 $\int_{|z|\le 2L} k(z)d^2z\le C_L$，故 Young 不等式给首项。第二项由[一次位置差 (3)](boundary.md)。

对 (4) 右端用 (2)、(5) 及 Cauchy，得 $C_L\sqrt r\|h\|_2\|Z\|_2$。将 $h$ 和 $Z$ 同时旋转，左侧正是相应配对的导数。旋转不改两份范数且体窗始终在同一个球中。沿至多三段有限转角积分，指数柱张成稠密即得 (1)。
