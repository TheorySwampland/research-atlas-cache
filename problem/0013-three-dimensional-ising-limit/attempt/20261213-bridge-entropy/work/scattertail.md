# 动量转移的双侧尾和严格的逆响应流

## 1　单档到全强度

采用[核稿](scatterkernel.md)、[连续谱稿](scatterstrict.md)的全部候选前提。$t>0$，$r$ 为任一满足 $tV(r)=1$ 的正数，$M_{t,p}$ 为随机后验协方差作用于平面波后的谱测度，质量 $d_t(p)$。以下为纸面候选。

对 $p\ne0$ 有
$$
 \boxed{\quad
 0\le W(p)-k_t(p)\le C_\eta W(p)(r|p|)^{-\eta}
     \quad(r|p|\ge1,\quad 0<\eta<2\alpha-1).
       \quad}                                                      \tag{1}
$$
从而 $\int_0^\infty M_{t,p}(\mathbb R^3)\,dt=W(p)$ 对**每个** $p\ne0$ 成立。有某共同 $\delta>0$，$B\ge2$，
$$
 \boxed{\quad
   \int_0^\infty M_{t,p}
      \big(\{|q|>B|p|\}\cup\{|q|<|p|/B\}\big)\,dt
                     \le C W(p) B^{-\delta}.
    \quad}                                                        \tag{2}
$$
特别转移几乎必然不到零。这里对给定入射动量逐个成立，未先平均整个频带。

## 2　低强度的一个径向损失

只需证 $|p|=1$，其余按 $1/|p|$ 换单位。$W-k_t$ 非负，是预测均值的谱密度。它的谱总质量至多 $Cg(r)^2$。事实上在 $r$ 单位强度一时，单位体积的 $E\|m_1\|^2$ 一致有界，见[熵密度 (1)](noisedensity.md)对零信号的情形。放回原单位得到所述上盖。可能的谱奇异部分已由 $K_t\preceq G$ 排除。由径向性，
$$
             \int_{1/2}^2 |W(s)-k_t(s)|\,ds\lesssim r^{-2\alpha}
                                              \quad(r\ge1).
$$
右方付的体积只有一维，非常关键。$W$ 在该区间各阶导数有固定上盖，$k_t$ 由[核稿 (6)](scatterkernel.md)换单位后第 $j$ 阶至多 $C_j V(r) r^j\le C_j r^{j+2}$。用宽度 $r^{-1-\epsilon}/4$ 的一维光滑核在一点求值，核积分一并消去前 $j-1$ 阶矩。Taylor 余项与主项分别至多
$C_j r^{2-j\epsilon}$ 和 $C_j r^{1+\epsilon-2\alpha}$。先定小 $\epsilon$ 再选大 $j$ 得 (1)。这一步使用 $2\alpha>1$。于是核稿时间积分逐点有正确的零端，另一端用 $k_t\le1/t$。

## 3　固定强度的空间余量

在 $t=1$ 单位，记 $Y_p(x)=(C_1 e_p)(x)$。存在某 $\zeta>0$ 使
$$
       E|Y_p(v)-Y_p(0)|^2\le C |v|^\zeta
                              \quad(|v|\le1),                      \tag{3}
$$
对全部入射动量一致。这里比较的是包含平面波因子的输出，不能另付 $|p|$。

给出幂余量的细节。只需估计 $\int \|C_1(v,y)-C_1(0,y)\|_{L^2(\Pr)}dy$，因同一物理坐标 $y$ 上两输入相同。令 $d=|v|$。$|y|\le 2\delta$ 的部分至多 $C\delta^{3-2\beta}$，$|y|\ge L$ 至多 $Ce^{-cL}$，其中 $d<\delta/10$，$L>10$。在中间，删去原点半径 $a<\delta/8$ 内报告，$d<a/4$。按[核稿第 2 节](scatterkernel.md)的恢复估计，误差在两位置分别至多
$$
       C\delta^{-M}(a^{3/2-\beta}+a^{3-2\beta}).
$$
可取固定 $M$，因为三点树界中除一条近边外最多两份 $\delta^{-\beta}$，漂移乘积中除近二点外至多两份同样因子，对大距用常数即可。删除后，首端两位置在共同无场盒中的条件磁化差至多 $C a^{-\beta}(d/a)^{\zeta_0}$，由[面报告 (3) 证明](tracepin.md)所用的清洁壁位移。另一端用距离 $\delta/8$ 的壁去中心预测，付 $C\delta^{-\beta}$。这些格上估计先以固定 $d,\delta,a,L$ 通过有限报告格极限，再按固定盒耗尽；或在全部报告的统一大盒上先估计差再送盒宽。故该段积分至多
$$
 C L^3\delta^{-M'}\{a^{3/2-\beta}
                              +a^{-\beta}(d/a)^{\zeta_0}\}.
$$
先取 $a=d^\epsilon$，$\epsilon$ 充分小，使括号有正幂，再取 $\delta=d^{\epsilon'}$，$\epsilon'$ 更小，$L=10+|\log d|^2$，得到 (3)。在单位球平均 $v$ 后用谱表示，$|q|\ge B$ 上 $1-\cos(qv)$ 在半径 $1/B$ 球中的平均有共同正下盖。于是
$$
       M_{1,p}(|q|>B)\le C B^{-\zeta}.
$$
小输出动量端用自伴性与解析平稳部分须谨慎，不能只把联合测度的两槽互换就得逐行上盖。下节另证所需估计。

## 4　低输出频率的逐行界

令
$$
         M(p,dq)=\int_0^\infty M_{t,p}(dq)\,dt .
$$
在 $\pi(dp)M(p,dq)$ 下两个动量可交换。先对固定 $t$ 证明。用大立方体截断实对称核 $C_t$，取双 Fourier 振幅
$$
   A_L(p,q)=\int_{D_L^2} e^{-iqx} C_t(x,y)e^{ipy}dxdy.
$$
$|A_L(p,q)|^2$ 对称。对 $q$ 以 $\pi$ 测度积分且除以体积并取期望，得截断输出的单位体积二次矩。先去掉 $y$ 的截断，误差由指数尾及边缘体积比消失，逐 $p$ 一致。剩下的测度是 $M_{t,p}$ 卷积大盒窗平方的近似恒等核。对两槽紧支连续测试得联合对称，时间积分仍成立。

对 $B\ge2$ 取 $f_B(q)$ 光滑径向截断，在 $|q|\le1/B$ 取一，$|q|\ge2/B$ 取零，介于零一。先将 $t$ 限于 $[B^{-\lambda},B^\lambda]$，其中 $\lambda>0$ 很小。记
$$
             J_B(p)=\int_{B^{-\lambda}}^{B^\lambda}dt
                                   \int f_B(q)M_{t,p}(dq) .
$$
在 $1/2\le|p|\le2$ 由对称性、(2) 前的总质量式及滑动幂，
$$
         \int_{1/2}^2 J_B(s)\,ds
             \le C \int_{|q|\le2/B} W(q)d\pi(q)
             \le C B^{-(3-b_+)} .
$$
这里再用径向性。令 $H_{t,p}(x)=E F_{t,p}(x)\overline{F_{t,p}(0)}$，$F$ 如[连续谱稿](scatterstrict.md)。由 (6) 的核界换单位，
$$
     |H_{t,p}|\le C t^{-2},\qquad
          |\nabla_p H_{t,p}|\le C t^{-2}r .
$$
将 $f_B$ 逆变换，得到 $J_B$ 的被积函数为对 $e^{ipx}H_{t,p}(x)$ 用尺度 $B$ 的 Schwartz 窗积分。于是 $\|\nabla J_B\|_\infty\le C B^{1+C_0\lambda}$，取固定 $C_0$ 即可。非负一维 Lipschitz 函数的内点值至多常数乘积分加上积分与斜率乘积的平方根。因 $3-b_+>1$，可选 $\lambda$ 使 $J_B(1)\le C B^{-\delta_1}$。

## 5　合并尾部与逆响应

在 $|p|=1$，$t<B^{-\lambda}$ 或 $t>B^\lambda$ 的全部质量由 (1) 和 $k_t\le1/t$ 至多 $C B^{-\delta_2}$。在中段换到 $r$ 单位，$r$ 与 $1/r$ 均至多 $C B^{\lambda/b_-}$，大输出端的积分由 (3) 至多
$C B^{\lambda-\zeta(1-\lambda/b_-)}$，减小 $\lambda$ 即为负幂。结合低端，按 $|p|^{-1}$ 换单位得 (2)。

最后记录一个带正号的精度结果。记
$$
         Q_t(p)=1/k_t(p)-t,\qquad Q_0(p)=1/W(p),\quad Q_0(0)=0 .
$$
则
$$
   \partial_t Q_t(p)=\frac{d_t(p)-k_t(p)^2}{k_t(p)^2}>0,\quad
          Q_t(p)\asymp t+Q_0(p).                                   \tag{4}
$$
上盖由核稿 (1)，下盖先用单调性及零端，再在 $|p|r\le1$ 时只积 $[t/2,t]$，用[严格性 (6)](scatterstrict.md)。$p=0$ 的零端由 $k_t(0)\asymp1/t$。特别真实非线性磁报告总是严格好于线性最优滤波，在 $|p|r\le1$ 范围内还好一个固定比例。因 $K_t(x)\ge0$，有
$$
 0\le Q_t(p)-Q_t(0)\le C |p|^2 r^2/V(r)\quad(|p|r\le1).
$$
这是 (6) 指数矩换单位和 $1-\cos(px)\le |px|^2/2$ 的结果。故在强报告端该差趋零，$b_+<2$ 用于此处。得到无接触常数的真空公式
$$
   Q_0(p)=\int_0^\infty
              \big[\partial_t Q_t(0)-\partial_t Q_t(p)\big]\,dt .  \tag{5}
$$
此积分绝对收敛，零端按 (4) 两项分别可积，无穷端按单位尺度 $k,d$ 的二阶解析上盖，差至多 $C|p|^2 r^2$。两份分别严格正仍没有给出差的符号。
