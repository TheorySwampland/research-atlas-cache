# 一枚圆盘上方的两份磁荷测度

沿用[局部三标稿 (6)](local.md#实际切线)、[支撑尺度稿 (2)–(4)](full.md#有一条腿站在高处)、[整球平方势](supply.md#全平面的势比较)和[一阶密度的空锥下盖](shell.md)等候选输入。$f\ge0$ 为有界紧支面密度，磁切线及单位任意。对面上 $x$ 和 $l>0$，写
$$
       Q_l(x)=q(f\mathbf1_{B(x,l)}),\qquad
       a_l(x)=g(l)Q_l(x),\qquad g(l)^2=K(l).
$$
令 $a>1/2$ 为滑动幂下端，固定 $0<\theta<a$。本页取 $r$ 为二幂，且 $(x,r)$ 满足
$$
 \boxed{\quad
       Q_r(x)>0,\quad \sum_{l>r}a_l(x)^2\le1,\quad
       K(l)Q_l(x)\le(r/l)^\theta K(r)Q_r(x)
                              \quad(l\ge r).
    \quad}                                                          \tag{1}
$$
半径上的求和和比较均在二幂网格中。端点费用记为
$$
          d\beta_f(y,w)=\tfrac12 |y-w|^2 f(y)f(w)
                                      J_f(y,w)\,d^2y\,d^2w .
$$
$J_f$ 是两法向腿及一远端腿的负截断核，$\beta_f$ 是非负测度，总量为 $B(f)$，参看[10 端式 (5)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#两点正测度和填回其它内场)。

## 双选择

存在统一常数 $A\ge2$、$\delta>0$，使任意小的 $0<\tau<1/4$ 至少有下列一项成立。
$$
 \begin{aligned}
  &\beta_f\{y,w\in B(x,Ar),\ |y-w|\ge\tau r\}
                        \ge c_\tau K(r) Q_r(x)^3 ,                 \tag{2}\\
  &\text{存在 }u\in B(x,Ar)\text{ 使 }
                  Q_{\tau r}(u)\ge\delta Q_r(x).                  \tag{3}
 \end{aligned}
$$
$\delta,A$ 在 $\tau$ 选定前即固定，$c_\tau$ 允许依赖 $\tau$。这里的关键是可以有任意外场，而 (1) 只用外层各盘磁荷。

## 在高处读实际磁化

置 $Q=Q_r(x)$，$m(t)=E_f X(x+t n)$。有以下三条估计，$M$ 为足够大的二幂，
$$
 \begin{aligned}
     m(M r)&\ge c K(M r)Q,\\
     m(M r)&\le C\sum_{l\ge M r}K(l)Q_l(x)
                         \le C' M^{-\theta} K(r)Q,\\
     m_{f\mathbf1_{B(x,Ar)^c}}(M r)
           &\le C'\, A^{-\theta} K(r)Q\qquad(A\ge 2M\text{ 为二幂}).
 \end{aligned}                                                       \tag{4}
$$
首项只留 $B(x,r)$ 内的源，按[高处一包投影](full.md#两份分配)，误差相对主项为 $O(M^{-\gamma})$。次项用[局部稿 (4)](local.md#就近取见证)的磁化环带上盖，先把 $M r$ 内的源按该尺度估计，再处理更外各环带。末项同理，所有源距观测高点至少为相应档半径的固定倍。两个上盖最后均用 (1) 的末式。

一阶密度满足
$$
                          s_f(x+r n)\ge c>0 .                       \tag{5}
$$
用[环带对数上盖 (3)](shell.md)和向上的空锥。以 $x+r n$ 为心时，小于 $r$ 的球内没有面源，其余环带磁荷用面上球的磁荷上盖，宽度至多差固定倍。按[梯度传递 (2)](measure.md)得
$-\log s_f(x+r n)\le C\sum_{l\ge r}a_l(x)^2$。由球容量上盖 $a_r(x)\le C$，(1) 给 (5)。

## 两份来自真实源的测度

依次选足够大的固定二幂 $M_1,N_1,M_2,N_2$，其中 $M_2\ge 2N_1$，使
$$
          m(M_i r)-m(N_i r)\ge c_i K(r)Q,\qquad i=1,2 .
$$
每次先固定 $M_i$，利用 $K(M_i r)\gtrsim_{M_i} K(r)$，再用 (4) 选 $N_i$。令 $I_i=[M_i r,N_i r]$，定义
$$
     \mu_i(dy)=\frac{f(y)}{K(r)}
               \left[\int_{I_i} L_f(y;x,s)\,ds\right]d^2y ,
           \qquad
     L_f(y;x,s)=\lim_{h\downarrow0}
                         E_f[T_y(h)T_x(s)]/h .
$$
由[刚体法向微分 (2)](full.md#有一条腿站在高处)，$|\mu_i|\ge c_i Q$。限制任意子源时对该部分的量有
$$
   \mu_i(E)\le \frac{m_{f\mathbf1_E}(M_i r)-m_{f\mathbf1_E}(N_i r)}
                        {K(r)}
             \le \frac{m_{f\mathbf1_E}(M_i r)}{K(r)} .
$$
选 $A$ 足够大固定，用 (4) 末项得
$$
 \boxed{\quad
       \mu_i(B(x,Ar))\ge c_0 Q,\qquad
       \mu_i(B(u,\tau r))\le C_0 Q_{\tau r}(u)
                        \quad(u\in B(x,Ar)).
      \quad}                                                        \tag{6}
$$
次式用 $M_i r$ 的清洁高点及远离小片的奇部预测。上盖常数与 $0<\tau<1/4$ 无关。

依[支撑尺度稿 (4)](full.md#两份分配)的折叠中转，$I_1,I_2$ 两高度始终有固定比例的分离，故
$$
     f(y)f(w) K_f^\perp(y,w)\,d^2y\,d^2w
                    \ge c\frac{K(r)}{r^2}\,\mu_1(dy)\mu_2(dw)
                                                                    \tag{7}
$$
在 $y,w$ 互离处。此式本身不要求所有面源都在一个有限倍圆盘中。对端点在 $B(x,Ar)$、相距至少 $\tau r$ 时，按 (1)，$\sum_{l\ge r}K(l)Q_l(x)\le C K(r)Q$，故[局部三标 (6)](local.md#实际切线)与 (5) 给
$$
                         J_f(y,w)\ge c_\tau Q K_f^\perp(y,w).
$$

最后令 $\delta=c_0/(2 C_0)$。若 (3) 失败，则每个 $y\in B(x,Ar)$ 的 $\tau r$ 邻域至多收到 $\mu_2$ 的 $c_0 Q/2$。由 (6) 两份测度的乘积至少有 $c_0^2 Q^2/2$ 留在 (2) 的区域。将 (7) 及三标下盖相乘，保留 $|y-w|^2\ge\tau^2 r^2$，得到 (2)。
