# 贴近实时间轴的一致远能量界

**ising-05 第四批，Lacia，2026-12-12 UTC，条件证明。** 沿用[复高度稿 (3)–(5)](tube.md)、03 [平均秩一 (1)](../../20261211-ising-c4-03-even-channel/annealed.md)、[远端标定 (8)](../../20261211-ising-c4-03-even-channel/plane/slit.md)与[无参考窗单位 (4)–(5)](../../20261211-ising-c4-03-even-channel/plane/energy.md)的候选前件。固定实际归一磁切线。$A$ 为正时间能量，$\Omega=1$，$P_z=e^{-zA}$。本页用 $\nabla$ 的真面位置 $y$ 表示能量分布。

## 结论

令 $F$ 为真面上支在半宽 $S>0$ 的原点方片的有界乘法。对 $z$ 在开右半平面，远端能量测度有逐点上盖
$$
       \boxed{\qquad
           \|(\nabla P_zF\Omega)(y)\|^2
              \le C\|F\|_\infty^2
                       \frac{(S+|z|)^3}{|y|^6}
                     \qquad (|y|\ge C_0(S+|z|))
       \qquad}                                                       \tag{1}
$$
以几乎处处计，没有 $(\Re z)^{-1}$ 的损失。特别，
$$
       \int_{|y|>R}\|(\nabla P_zF\Omega)(y)\|^2\,d^2y
             \le C\|F\|_\infty^2 (S+|z|)^3 R^{-4},
                   \qquad R\ge C_0(S+|z|).
$$
若 $\psi$ 是实时间上支在 $[-L,L]$ 的有限复测度，且
$\zeta=\int P_{it}F\Omega\,d\psi(t)$ 在能量型域中，则
$$
    \boxed{\qquad
       \|(\nabla\zeta)(y)\|
           \le C\|F\|_\infty |y|^{-3}
                 \int (S+|t|)^{3/2}\,d|\psi|(t),
               \qquad |y|\ge 2C_0(S+L).
     \qquad}                                                        \tag{2}
$$
这包含紧支光滑实时间平均。未假设单枚零面有界读数本身在能量图中。与[复高度稿 (2)](tube.md)的区别在于本页用了乘法上确界，暂不把 (2) 中的系数直接用在无界磁乘法。

## 远端任意有界读数下的小窗比较

取 $S\le1$、$\|F\|_\infty\le1$，把 $|z|$ 也限于一以内。以下用 $R$ 表 $|y|$ 的量级，$R\le|y|\le2R$，$R$ 充分大。以[平方标定稿](square.md)的同形磁窗取
$$
      d_*(h)=1/B_X^\circ(A_h,A_h)\asymp h^{-3},\qquad
             d_*(h)/d(h)\longrightarrow1 .
$$
对远离 $y$ 至少 $cR$ 的上侧读数 $U,V$，各自上确界至多一，令
$$
        C(h;U,V)=E[\overline{\Gamma_\xi(A_h^y,U)}
                                      \Gamma_\xi(A_h^y,V)] .
$$
有固定 $\eta>0$，对 $0<l\le h\le R^{-1}$，
$$
    |d_*(h)C(h;U,V)-d_*(l)C(l;U,V)|
                   \le C R^{-3}(h/R)^\eta .                        \tag{3}
$$
这里允许支撑贴近真面，常数不依赖其高度下界。

先令 $h/2\le l\le h$。在 03 平均秩一 (1) 以 $A_l^y,A_l^y$ 为内端，外端为 $U,V$，参考尺度 $h$ 与 $aR$，其中 $a>0$ 固定充分小。近端用小清洁壳替换，有一致的上确界。该式将 $C(l;U,V)$ 写成一份固定外端系数乘近端与参考远磁点的两份条件协方差的乘积均值，加 $O((h/R)^{3+\eta})$。外端系数在 $l,h$ 两种内端相同，且一致有界，由那一稿 (2) 前的 $N(G)$ 上盖。原格的单站参考远端可换成同高光滑磁窗，以 03 远端标定 (8) 的有界清洁替身和同一分解即可。由该式和二幂尾和，两种近端的参考读数之比等于
$$
              B_X^\circ(A_l,A_l)/B_X^\circ(A_h,A_h)
                                         +O((h/R)^\eta) .
$$
因此消去共同外端系数、再乘 $d_*(l)$ 得到 (3) 的邻档版本。上式可以先在格上消去单站参考，再用整面强收敛传连续场，正如 03 远端标定稿末节。读数有界时按共同上确界以柱函数逼近。复读数分实虚部。余下尺度沿二幂求和即得 (3)。

## 以共轭的两个高度同时接近边界

固定 $r\in(0,1]$。取非负有界权 $b(y)$，支在 $R\le|y|\le2R$，$\int b\,d^2y=1$。用[复高度稿](tube.md#复高度的有界磁窗)粘合所得的 $C_h(z;y)$，其窗先在 $h^{-1}$ 截断。对右半环 $1/2<|\lambda|<2$、$\Re\lambda>0$，令
$$
 \begin{aligned}
     Q_h(\lambda)&=R^6d_*(h)\int b(y)
             \langle C_h(r/\bar\lambda;y),
                             C_h(r\lambda;y)\rangle\,d^2y,\\
     E(\lambda)&=R^6\int b(y)\langle
                  (\nabla P_{r/\bar\lambda}F\Omega)(y),
                  (\nabla P_{r\lambda}F\Omega)(y)\rangle\,d^2y.
 \end{aligned}
$$
两式在此右半环全纯。对 $E$ 只用给定 $b$ 有界，故不必先知道逐点密度的全纯性。在目标 $|\lambda|=1$ 两个高度相同。在实段 $1/2\le\lambda\le2$，(3) 和截断的指数小误差给
$$
      |Q_h(\lambda)-Q_{h^2}(\lambda)|
                        \le C R^3 (h/R)^\eta .                     \tag{4}
$$
这里的 $U,V$ 为同一 $F$ 在高度 $r/\lambda,r\lambda$ 的读数，二者离 $y$ 都有水平距离下盖。即使 $r$ 比 $h$ 更小，粘合的时间次序仍是真面条件协方差。对每个固定 $r$ 和实 $\lambda$，由[平方标定 (1)](square.md)知 $Q_h(\lambda)\to E(\lambda)$。

对复变量采用更精细的[复高度稿 (5)](tube.md)。在该稿的半圆盘上，圆弧调和测度对 $|z|\le c_0R/2$ 有 $C\Re z/R$ 上盖，直接将 $\arctan$ 从同虚部的虚轴点沿水平方向积分即可。因而对 $h\le R^{-1}$，
$$
         |Q_h(\lambda)|+|Q_{h^2}(\lambda)|
                  \le C\exp\big(C(r/R)\Re\lambda\,\log(R/h)\big).
                                                                    \tag{5}
$$
这里 $\Re(1/\lambda)\le4\Re\lambda$。右边指数是调和函数，乘一个全纯标量即可除掉。

在右半环的第一象限部分，实段的调和测度在 $|\log|\lambda||\le(\log 2)/2$ 时至少 $c\Re\lambda$。确实令 $u=\log|\lambda|$，$\theta=\arg\lambda$，这是宽 $2a=2\log 2$、高 $\pi/2$ 的矩形，用下解
$$
             \cos(\pi u/(2a))\,
          \frac{\sinh[(\pi/(2a))(\pi/2-\theta)]}
               {\sinh[\pi^2/(4a)]}.
$$
边界上只有底边不为零，且至多为一。第四象限反射即可。将 (4) 与 (5) 合用，若 $R^3(h/R)^\eta\le1$，有
$$
     |Q_h-Q_{h^2}|
       \le C\exp\!\left(C\frac rR\Re\lambda\,\log(R/h)\right)
                     [R^3(h/R)^\eta]^{c\Re\lambda}.                \tag{6}
$$
取 $R$ 大到第一项的 $\log(1/h)$ 系数小于后一衰减率的一半。

## 先选起始窗再求和

取目标 $\lambda_0=e^{i\theta}$，$\kappa=\cos\theta>0$，选
$$
          h_0=R^{-M/\kappa},\qquad h_{n+1}=h_n^2
$$
其中 $M$ 为充分大固定常数。按 (5)，$|Q_{h_0}(\lambda_0)|\le C$，因为 $\kappa\log(R/h_0)\le(1+M)\log R$。按 (6)，
$$
          |Q_{h_n}(\lambda_0)-Q_{h_{n+1}}(\lambda_0)|
                                 \le C R^{-c'2^n}
$$
其中 $c'>0$ 不依赖 $\kappa$。更一般地，此列在 $|\log|\lambda||<(\log 2)/2$ 的开右半环局部一致收敛，因每个紧集上 $\Re\lambda$ 有正下盖。故在目标处其极限由实段及全纯唯一性恰为 $E(\lambda_0)$。这给 $E(\lambda_0)\le C$，不依赖 $b,r,\kappa$。取任意上述 $b$ 得 (1) 的单位版本。

一般情形按长度 $S+|z|$ 换单位，面乘法上确界不变，能量密度乘长度的负三次方，见[相对梯度 (3)](rank.md)，得 (1)。最后先取 $P_\epsilon\zeta$，在 (1) 对 $z=\epsilon+it$ 积分用 Minkowski，再按能量范数送 $\epsilon\downarrow0$，证 (2)。有共同零测集问题时可先在任意非负有界权的二次范数下用 Minkowski，再取权逼近。证明没有把 $h\to0$ 与实时间边界同时交换。
