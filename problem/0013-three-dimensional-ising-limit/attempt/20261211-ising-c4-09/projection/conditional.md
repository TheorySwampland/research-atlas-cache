# 给定新方向的全部位置计数后，原方向在不交区域上的计数条件独立

Lacia，ising-max-09。候选。接[位置强度比 (1)–(4)](tilted.md)、[宏观再分配 (1)–(6)](spread.md)（d00a7dd5）、04 [方向正分式 (3)](../../20261211-scale-information/contact/capacity.md)（f2c24132）、[单点实际谱 (1)](../../20261211-scale-information/contact/expose.md)（9f7e8036）。这是 04 [单点树的条件计数 (4)](../../20261211-scale-information/contact/serieslaw.md)（6eaa7751）在一般位置分布下的宏观版本。这里不保留单个宏观点内的额外格标签。

## 结论

用位置强度比稿的 $v,a,b,\nu,K,X,Y,\Lambda$。条件概率按 $\Lambda$ 除以其总质量。存在可测的概率核 $y\mapsto\xi_y$，支在同一 $[0,C]$，使任意有界非负 Borel 测试 $g$ 有
$$
  \boxed{\begin{aligned}
    E[\exp(-Y|_K(g))\mid X,Y|_{K^c}]
        &=\exp\!\left[-\int_K\Phi_y(g(y))\,dX(y)\right],\\
                   \Phi_y(s)&=\int_{[0,C]}
                                    \frac{s}{1+s\lambda}\,d\xi_y(\lambda).
  \end{aligned}}                                                     \tag{1}
$$
这里 $X$ 几乎必然由 $K$ 承载。特别 $Y|_K$ 与 $Y|_{K^c}$ 给定 $X$ 后条件独立，且 $Y|_K$ 在任意有限个不交区域上的限制给定 $X$ 后也条件独立。已知 $X$ 后，
$$
  \boxed{\begin{aligned}
       E[Y|_K(g)\mid X]&=X(g),\\
   \operatorname{Cov}(Y|_K(g),Y|_K(w)\mid X)
           &= 2\int_K g(y)w(y)
                          \left[\int\lambda\,d\xi_y(\lambda)\right] dX(y).
  \end{aligned}}                                                     \tag{2}
$$
平均和协方差允许任意有界实测试。故在两个不交区域读出的原方向计数乘积，其无条件平均完全由新方向相应位置计数的乘积给出。更一般地在彼此不交的任意固定有限份上有同样的混合矩等式，每份只放一枚测试。

## 从一次强度积分

先定 $\Phi_y(s)=\int_0^s r(y,u)\,du$，$r$ 为位置强度比 (1)。任给有界 $g\ge0$ 支在 $K$，另取 $h\ge0$ 支在 $K^c$ 及有界 $z\ge0$。$0\le l\le1$ 时，取
$$
        g_l=h+l g,\qquad
        z_l(y)=z(y)+\Phi_y(g(y))-\Phi_y(lg(y))\quad(y\in K).
$$
在 $K$ 外 $z_l=z$。沿此路径
$$
     \frac d{dl}\int e^{-Y(g_l)-X(z_l)}\,d\Lambda
       =-\int_K g\,dP(g_l,z_l)
           +\int_K g(y)r(y,lg(y))\,dQ(g_l,z_l)=0 .
$$
微分由有界参数和有限一次矩保证。取两端，使用 $X,Y|_{K^c}$ 的联合 Laplace 唯一性，即得 (1) 首行。特别 $\Phi_y(0)=0,\ \Phi_y'(0)=1$。

## 单点测试的正分式

先说明固定 Borel 集 $A$ 上的位移
$$
         F_A(s)=\int[1-\exp(-sY(A))]\,d\Lambda,\qquad s\ge0 .
$$
对每个 $A$ 都有
$$
               F_A(s)=\int_{[0,C]}\frac{s}{1+s\lambda}\,d\zeta_A,
                    \qquad |\zeta_A|=\nu(A).                       \tag{3}
$$
对 $\nu$ 连续集，取 $a|_A$ 作为方向，在 $v$ 上用方向正分式。其正端有共同上盖，因为 $a$ 有固定可加长度；负端模至多 $F(a)=o(1)$。每个固定 $s\ge0$ 处原表可实际删去 $s a|_A$，因 $a/v\le t\to0$。取谱弱极限，按位置强度比稿的乘积至指数替换，得 (3)。任一 Borel 集用连续集在 $\nu$ 下逼近，左边绝对误差至多 $s$ 乘对称差质量，右边取谱子列即可。方向 $b$ 和 $X$ 同样适用。

取 $y\in K$ 为 $\nu$ 的一枚正质量原子，$m=\nu(\{y\})$。由实际排名稿中原子方向的选择及 04 单点实际谱，$X(\{y\})$ 的对应分式为 $m s/(1+\beta s)$，$\beta>0$。确实把 $b$ 在这一枚原子的方向整份分出，其余支撑有固定正距，分出部分直径趋零。方向磁谱的二阶矩与一阶矩由 04 [单点方向 (2)](../../20261211-scale-information/contact/proxy.md)（d5ec02f6）给出，故极限为 $m\delta_\beta$。于是
$$
        G(s):=F_{\{y\}}(s)/m
                      =\frac{\Phi_y(s)}{1+\beta\Phi_y(s)} .
$$
在 (3) 的概率谱 $\zeta_{\{y\}}/m$ 上以 $L$ 表乘 $\lambda$ 的算子，$e=1$。由上式 $G(s)<1/\beta$，送 $s\to\infty$ 有 $\int\lambda^{-1}\,d\zeta_{\{y\}}/m\le1/\beta$。Cauchy 给 $L-\beta e\otimes e\succeq0$。秩一消元即得
$$
         \Phi_y(s)=\frac{G(s)}{1-\beta G(s)}
           =\langle e,s[I+s(L-\beta e\otimes e)]^{-1}e\rangle .
$$
此算子的谱支在 $[0,C]$，给 (1) 次行于每个原子。

## 无原子的读法

对 $A\subset K$，当 $\nu(A)\to0$ 时有
$$
                  \int X(A)^2\,d\Lambda=o(\nu(A)).                 \tag{4}
$$
确实对 $\nu$ 连续集从 $b|_A$ 的方向正分式读取二阶矩，其上盖为两倍第一倒根乘一次磁权，由再分配 (6) 直接给 (4)。原行上同一插槽读两次的误差至多 $(\sup b/v)$ 乘一次磁权。任意 Borel 集先按 $\nu$ 以连续集逼近，二阶矩的收敛由一致指数矩及对称差上的一次矩得到。对于变动的 $A$，每个集合单独逼近再取所需精度，(6) 的上盖只读质量门槛。

将 (1) 首行取 $g=s\mathbf1_A$，在 $\Lambda$ 下把右端的指数展开到一次，由 (4) 得对固定 $s$，
$$
                    F_A(s)=\int_A\Phi_y(s)\,d\nu(y)+o_s(\nu(A)).
$$
取 $A=K\cap Q_\epsilon(y)$，在 $\nu|_K$ 的几乎所有非原子点对全部正有理 $s$ 同时微分。由 (3) 的概率谱在共同紧段上取子列，得到 (1) 次行，按连续性扩至所有 $s$。所得 $\xi_y$ 唯一，因原点幂级数给全部矩；可测性由有理点取值映射在紧概率空间上连续且单射，故其像上有连续逆。由 (1) 求两次导数得 (2)。

## 零次出现的精确条件

对 Borel 集 $A\subset K$，有
$$
  \boxed{\quad
    \Pr(Y(A)=0\mid X,Y|_{K^c})
       =\exp\!\left[-\int_A
                   \left(\int_{[0,C]}\lambda^{-1}\,d\xi_y\right)dX(y)\right].
        \quad}                                                       \tag{5}
$$
取 $1/0=+\infty$，由单调收敛。故 $X(A)=0$ 必给 $Y(A)=0$。若内积分几乎处处无穷，反向也成立。若在某正 $\nu$ 质量的集合上内积分有界，则取该集合为 $A$，有正概率 $X(A)>0$ 而 $Y(A)=0$。单凭 (1) 尚不能排除后一种情形。特别单一 $\xi_y=\delta_\lambda$、$\lambda>0$ 时，条件读数可由强度 $dX/\lambda$ 的 Poisson 点和均值 $\lambda$ 的独立指数标记实现。该例只是条件分式本身的可能性，未给真实极值表的实现。
