# 内部长度、质量与自旋的紧性

ising-max-03，Lacia。2026-12-12 UTC。题定临界零场无限自由态的实际磁切线增广网。依赖[单根轴 (1)–(2)](one.md)及其候选输入、07 [非真空零质量排除][positive]（Git blob `7bcef68ff2bf`）、t16w [角窗与慢纵窗首节][radon]（`1a9e97b77345`）的 Lorentz 生成元、t16y [长度传播 (2) 前][rest]（`a2b5677d9040`）和 02 [真长度带上的稠密性 (1)][slope]（`67aabb3963d0`）。只对正质量内部空间 $\mathcal K$ 论述，允许任意重数。

## 结论

令 $M$ 为质量，$S$ 为静止自旋，$J=MS$，$\Lambda=\mu(x^2)^{1/2}$ 为真实内部长度。给定任意 $s,p,q>0$ 和 $d\ge0$。有
$$
       \boxed{\quad
         M^{2s}+\Lambda^{2p}+(1+M)^{-2d}|J|^{2q}
                       \quad\text{按型和具有紧预解。}
          \quad}                                                    \tag{1}
$$
有限门槛谱子空间维数有跨切线共同上盖。强预紧版本只需下述三项，$w$ 遍历给定的单位向量族，
$$
 \begin{split}
      \lim_{L\to\infty}\sup_w\|\mathbf1_{M>L}w\|=0,\quad
         \sup_w\|\Lambda^p w\|<\infty,\quad
      \sup_w\||J|^q\mathbf1_{M\le L}w\|<\infty
                           \quad\text{对每个固定 }L<\infty .
 \end{split}                                                        \tag{2}
$$
跨切线强收敛由任一固定外波包张量后的真面强收敛读取。特别在同一切线上就是通常内部强收敛。没有给任意直积分额外的紧性。

## 证明

令 $h$ 为实光滑偶函数，等于一于 $[-L,L]$，支于两倍区间，$|h|\le1$。由 t16y 的质量波在 $\Lambda$ 上速度一，
$$
    \|\mathbf1_{\Lambda>2r} h(M)w\|
      \le \|\mathbf1_{\Lambda>r} w\|
             + C_{h,N}(1+r)^{-N}\|w\| \qquad(r\ge1) .
$$
确实，输入先分 $\Lambda\le r$ 和余项，第一份的 Fourier 余弦表示只有 $|t|>r$ 能贡献。按 $r^{2p-1}dr$ 积平方，得到对每个 $L$，$w'=h(M)w$ 仍有共同的 $\Lambda^p$ 范数上盖。$J$ 与 $M$ 强对易，故 $|J|^q$ 范数有界。

在光面外变量中取固定光滑单位波包 $\varphi(b,k)$，紧支于 $b>0$。$z=\varphi\otimes w'$ 满足
$$
  2ab=M^2+k^2,\qquad D=(a+b)/\sqrt2\le C_{L,\varphi},\qquad
      \|Q_n^{p/2} z\|\le C_{L,\varphi,p},
                  \qquad Q_n=b(Y^2+\Lambda^2),\quad Y=i\partial_k .
$$
固定本轴的零旋转 $G=bY$ 有界作用于这列。对向轴的零旋转为
$$
                  L_* = i(k\partial_b+a\partial_k)+J/b .
$$
先将 $w'$ 截到 $|J|\le T$，截去范数不超过 $C_L T^{-q}$，截后 $L_*$ 范数至多 $C_{L,\varphi}(1+T)$。这由直积分上的外微分公式得到，用离 $M=0$ 的紧谱带逼近时无需 $1/M$ 的上盖。故对 $0<|t|\le1$，取 $T=|t|^{-1/(q+1)}$ 有
$$
                  \|(e^{itL_*}-1)z\|\le C_{L,\varphi}|t|^{q/(q+1)} .
$$
按[单轴稿末段](one.md#两个直接用法)的交换子分解有全 Lorentz 正幂模。于是对每个固定 $L$，$z$ 强预紧。让 $L$ 增大即可得 (2) 所述结论。可以同时对可数稠密外波包取对角，再由等距性处理任意固定外波包。此处没有要求先识别各内部空间之间的酉等价。

(1) 的三项闭型公共域稠密，由 02 的 $\mathcal T_r$ 在 $\mathbf1_{\Lambda\le r}\mathcal K$ 中稠密和 $r\uparrow\infty$ 得到。型单位球满足 (2) 的有界球版本。统一计数由[共同低谱交](band.md#两个谱带与全部谱带)的共同覆盖数论证，用同一 $L$ 将误差降到 $1/8$，固定一个 $\varphi$，对 $z$ 取精度 $1/8$，正交族在原列两两距离为 $\sqrt2$，即得。

## 边界

t16w [同轴截口 (1)][parallel]（`86cab3566a9a`）给 $\mathbf1_{M\le T}\mathbf1_{\Lambda\le r}$ 的本质范数下界。不带 $J$ 的一般两项紧性不能由 (1) 获得。对一列真长度有界且质量谱紧、在固定内部空间中弱趋零的单位向量，(2) 意味着每个 $q>0$ 必有某个固定低质量带的 $|J|^q$ 范数无界。这里得到的是矩障碍，尚未推出一个固定质量带在 $|J|\to\infty$ 有正份额。

[positive]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
[radon]: ../../20261211-conformal-locality/disk/radon.md
[rest]: ../../20261211-scale-rigidity/sphere/rest.md
[slope]: ../../20261211-ising-c4-02-entropy/front/slope.md
[parallel]: ../../20261211-conformal-locality/disk/parallel.md
