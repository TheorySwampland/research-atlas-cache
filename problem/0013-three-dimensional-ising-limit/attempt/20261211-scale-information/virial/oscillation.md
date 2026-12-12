# 底边斜率比的定量反演

ising-04，Lacia。模型、单位、记号及候选输入同 [等腰恢复 (1)–(7)](renewal.md)。取两条单位距归一的实际磁切线 $X,Y$，置
$$
 \epsilon=\sup_{x\le y}|r_X(x,y)-r_Y(x,y)|,\qquad
 f(y)=\rho_X(y)/\rho_Y(y),\qquad
 H_A=\sup_{|y-y'|\le A}|\log f(y)-\log f(y')| .
$$
以下常数在全部这类切线上一致。存在 $\theta>0$ 使
$$
 \boxed{\qquad
     H_1\le C\epsilon^\theta,\qquad
     |\log f(y)|+
        \left|\log\frac{K_X(e^y)}{K_Y(e^y)}\right|
                    \le C(1+|y|)\epsilon^\theta .
       \qquad}                                                       \tag{1}
$$
只要求实读数，不对 $r_X-r_Y$ 的导数作先验小量假设。

## 先得一个小斜率

对每个固定 $A$，有 $H_A\to0$ 当 $\epsilon\to0$。否则按出现偏差处的 $y$ 将两份共同换元到 $y=0$，再分别恢复单位距二点为一。$H_A$ 的差值及 $\epsilon$ 都不变。以紧性抽取两枚极限，$r$ 在每个固定紧段连续，因此两枚极限上的 $r$ 完全相同。由 [精确恢复](renewal.md#精确恢复) 两份 $K$ 相同。正紧段的磁二点导数也收敛，矛盾。特别对任意指定的小 $c>0$，在 $\epsilon$ 充分小时
$$
                       \frac{f(x)}{f(y)}\le e^{c(1+|x-y|)}.         \tag{2}
$$

另有
$$
                    \sup_{x\le y}|\partial_y^2 r_X(x,y)|\le C .
                                                                    \tag{3}
$$
把底边换成单位长，只需对 $b=e^{y-x}\ge1$ 证明。$b$ 在固定紧段用 [三标投影的分离导数](triple.md#奇磁投影)。$b$ 大时用 [三角形稿 (4)](triangle.md#两个边界读数) 的证明，固定底边在 $[3/4,5/4]$ 近处。对 $b\partial_b$ 求两次导数，远侧的磁点在大小与 $b$ 可比的壳内，每次磁点导数给一份 $1/b$，链式法则至多以相同数量的 $b$ 抵消。底边的一次导数同时存在，远点坐标 $\sqrt{b^2-u^2/4}$ 的各固定对数导数与一次 $u$ 导数仍满足此上盖。中心化近对的余量估计不变。因此两次对数导数后的余项仍至多 $C K_X(b)$，得到 (3)。取步长 $\sqrt\epsilon$ 的向前差商，
$$
                     \sup_{x\le y}|w_X(x,y)-w_Y(x,y)|
                                          \le C\sqrt\epsilon .
$$

## 一步的误差

使用 [等腰核 (3)](renewal.md#一个向短距离看的概率核) 的两条链。对充分小的 $\epsilon$，
$$
              \sup_y\int\left|P^X_y(dx)
                      -\frac{f(x)}{f(y)}P_y^Y(dx)\right|
                                  \le C\epsilon^\theta .           \tag{4}
$$
在 $y-T\le x<y$，两项的公共因子正是 $\rho_X(x)/\rho_X(y)$，至多 $C e^{2\beta(y-x)}$。$p$ 一致离零，$w$ 有界，故这一段的费用至多 $C e^{2\beta T}\sqrt\epsilon$。在 $x<y-T$，用 [跳幅指数尾 (4)](renewal.md#一个向短距离看的概率核) 及 (2) 中足够小的 $c$，得 $C e^{-\xi T/2}$。令 $T$ 是 $\log(1/\epsilon)$ 的小固定倍，得 (4)。

现在只用 $Y$ 链。由 (4)，
$$
                     |E_y^Y f(S_1)-f(y)|\le C\epsilon^\theta f(y).
$$
固定 $A\ge2$，对 $z<y\le z+A+1$ 送到 [穿过同一阈值](renewal.md#穿过同一阈值) 的多走一步的停时，有
$$
             \left|f(y)-\int f\,dM_{y,z}^Y\right|
                                  \le C_A\epsilon^\theta f(z).     \tag{5}
$$
确实，将一步误差沿路径相加，停前在 $[z,z+A+1]$ 用 (2) 及平均停时上盖。最后一步的起点为 $S_{\tau_z}$，用 (2) 和停时超越量指数尾。先截到固定步数，未过阈值时 $f$ 受 $C_A f(z)$ 上盖，停住后用同一指数尾给一致可积性。

## 固定长度上的收缩

当 $|y-y'|\le A$，取 $z=\min(y,y')-1$。两份 $M_{y,z}^Y,M_{y',z}^Y$ 的公共部分至少为 $\delta>0$，由 [等腰稿 (6)](renewal.md#穿过同一阈值)，与 $A$ 无关。将 $f(x)$ 在 $x<z-A$ 时换成 $f(z)$。设 $H_1$ 足够小，换去的误差除以 $f(z)$ 至多
$$
            C H_1 e^{-c_1 A}
$$
对两份积分分别成立。确实，在该尾部，
$$
    |f(x)/f(z)-1|
            \le (1+|x-z|) H_1 e^{(1+|x-z|)H_1}
$$
可直接用 [停时指数尾 (5)](renewal.md#穿过同一阈值) 积分。换后 $f/f(z)$ 的振荡至多 $e^{H_A}H_A$。由共同部分消去及 (5)，
$$
      \frac{|f(y)-f(y')|}{f(z)}
          \le (1-\delta)e^{H_A}H_A
                             +C H_1 e^{-c_1 A}+C_A\epsilon^\theta .
$$
转为对数差至多再乘 $e^{2H_A}$。先把 $A$ 固定到使 $C e^{-c_1 A}<\delta/4$，再使 $\epsilon$ 小到 $H_A$ 充分小。取上确界，由 $H_1\le H_A$ 得 $H_A\le C'_A\epsilon^\theta$。较大 $\epsilon$ 时滑动幂直接给 (1) 第一式。

最后，
$$
        \frac{K_X(e^y)}{K_Y(e^y) f(y)}
                =\int_y^\infty\frac{f(x)}{f(y)}
                                    \frac{\rho_Y(x)}{K_Y(e^y)}\,dx .
$$
积分权为概率，按滑动幂在 $x-y$ 有一致的指数尾。由刚得的 $H_1$，右侧与一之差至多 $C H_1$，对小 $\epsilon$ 成立。令 $y=0$ 得 $|\log f(0)|\le C H_1$。逐单位步求和给 (1) 的后一式。其余 $\epsilon$ 直接用滑动幂及 $\rho/K$ 的正上下界。

**范围。** 误差上盖不随所读的底边绝对长度而改变，但 $\epsilon$ 暂取在所有尺度及全部 $x\le y$ 上。没有由定量反演推出其在不同格距上的趋零。
