# 两份弱正场动量谱的高频比较

采用[导数稿 (2)](derivative.md)记号。频率在 $\mathbb T^3=(-\pi,\pi]^3$，$dk_*=(2\pi)^{-3}dk$。按[正场谱定理](../../../20261211-tangent-uniqueness/scale/spectrum.md)，$B_H$ 的 Fourier 变换 $\Pi_H\,dk_*$ 是偶概率。写 $A_*(r)=q_r/p_r$，故 $A(x)\asymp A_*(|x|_\infty)$ 于 $x\ne0$，$k_H\asymp 1/A_*(s)$。由[热臂双侧幂](../../../20261211-tangent-uniqueness/thermal/wedge.md)及准乘，有某个 $\delta>0$ 满足

$$
          c(r/l)^{1-\delta}\le A_*(r)/A_*(l)
                             \le C (r/l)^\delta,\qquad 1\le r\le l. \tag{1}
$$

**结果。** 有一枚与 $H$ 无关的对称正测度 $\nu$ 支在穿孔环面，$\int |k|^2\,d\nu<\infty$，满足

$$
          A(x)=\int(1-\cos(k\cdot x))\,d\nu(k),\qquad
                    x\in\mathbb Z^3 .                                \tag{2}
$$

其单步值 $A(e_i)=1$。任意固定实光滑 $\varphi$ 紧支在 $\mathbb R^3\setminus\{0\}$，有

$$
 \boxed{\quad
       \left|\,k_H^{-1}\int\varphi(r k)\Pi_H(k)\,dk_*
                      -\int\varphi(r k)\,d\nu(k)\right|
                   \le C_\varphi A_*(r)(r/s)^\eta ,
                    \qquad r_0(\varphi)\le r\le s .
       \quad}                                                        \tag{3}
$$

所以同一条移动频带，只要高于两个正场的特征频率，在各自的单步损失单位下有共同首项和严格幂余量。存在常数 $\Lambda>1,\ c_0>0,\ r_0<\infty$，使 $r_0\le r\le c_0 s$ 时

$$
 \boxed{\quad
   \int_{1/r\le |k|\le\Lambda/r}\Pi_H(k)\,dk_*
               \asymp k_H A_*(r)
               \asymp \frac{q_r}{q_s}P(r,s) .
       \quad}                                                        \tag{4}
$$

$\nu$ 在同一带的质量可比于 $A_*(r)$。特别地，$\varphi$ 若非负且在 $1\le|z|\le\Lambda$ 上至少为一，则 (3) 给相对误差。没有假定 $\nu$ 有密度，也没有把频带的下界称为单个频率的下界。

## 带权紧性

令 $d\nu_H=k_H^{-1}\Pi_H\,dk_*$。对 $1\le l\le s$ 有

$$
 c A_*(l)\ \le\ \int \min(1,l^2|k|^2)\,d\nu_H(k)
                                  \ \le\ C A_*(l).                 \tag{5}
$$

先看 $l\le c_0s$。将 $k_H^{-1}(1-B_H(x))$ 对 $|x|_\infty\le l$ 的整数立方均匀平均。由[原格幂余量](derivative.md)与 (1)，这个平均可比于 $A_*(l)$。相应的 Fourier 权是

$$
       1-\prod_{i=1}^3
             \frac{\sin((n+1/2)k_i)}
                              {(2n+1)\sin(k_i/2)},\qquad n=\lfloor l\rfloor .
$$

它与 $\min(1,l^2|k|^2)$ 一致可比。小频由对 $1-\cos(k\cdot x)$ 平均及二阶展开，大频在至少一个坐标上用正弦分母使本因子模至多 $1/2$。中间紧带，若 $n\to\infty$，按 $n k$ 重缩后为 sinc 乘积且离一有正距，有界 $n$ 用非零点严格性。其余 $l\asymp s$，用积分对 $l$ 单调、$A_*(l)\asymp A_*(s)$ 和总质量 $1/k_H\asymp A_*(s)$ 即得。

由 (5) 取穿孔环面上的模糊极限。当 $s\ge l$，

$$
         \int_{|k|\le 1/l}|k|^2\,d\nu_H(k)
              \le C A_*(l)/l^2\le C' l^{-1-\delta}.
$$

故固定 $x$ 时 $1-\cos(k\cdot x)$ 的积分可通过极限，由[导数稿 (2)](derivative.md)得到 (2)，亦得 (5) 的 $\nu$ 版本。对称测度的唯一性可直接用 (2)。任何支在穿孔环面的偶光滑测试均为 $1-\cos(k\cdot x)$ 的快速衰减线性组合，因为它在零点为零。其项的绝对积分可和，故所有模糊极限都相同。

## 带上的位置误差

取 $r_0(\varphi)$ 足够大，保证 $\varphi(rk)$ 的支撑在标准环面代表元的内部。其 Fourier 系数绝对值至多 $C_{\varphi,N}r^{-3}(1+|x|/r)^{-N}$。只取测试偶部，仍然在零点消失。故 (3) 的左边由每个系数模乘

$$
             |k_H^{-1}(1-B_H(x))-A(x)|
$$

再求和上盖。在 $0<|x|_\infty\le s$ 时，此项至多 $C A_*(|x|_\infty)(|x|_\infty/s)^\eta$。在更远处同式仍为上盖，因 $|B_H|\le1$，$1/k_H\lesssim A_*(s)\lesssim A_*(|x|_\infty)$。取 $N>6+\eta$，用 (1) 对 $|x|$ 求和即得 (3)。

## 确实有足量的高频质量

在 (5) 中先用 $l=\theta r$，取小常数 $\theta>0$，$r$ 足够大。内侧 $|k|<1/r$ 的贡献至多为 $C\theta^2 A_*(r)$，而总量至少为 $c\theta^{1-\delta}A_*(r)$。故固定 $\theta$ 充分小后，

$$
                 \nu_H\{|k|\ge1/r\}\ge c' A_*(r).
$$

另一端用 $l=r/\Lambda$，得到 $\nu_H\{|k|>\Lambda/r\}\le C\Lambda^{-\delta} A_*(r)$。取固定充分大 $\Lambda$ 消去这项，增加 $r_0$ 使 $l\ge1$ 即得 (4)。同理适用于 $\nu$。进一步，(5) 的直接上盖和 (1) 还允许 $r\asymp s$。

两正场在同一频带的比较仍保有原格热谱 $\nu$ 本身随频带移动的变化。将 $r$ 和 $k r$ 两个不同频带的主项直接认作相同，会提前假设所需的伸缩性质。
