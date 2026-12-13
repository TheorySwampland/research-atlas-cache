# 固定一份很小区域的标记个数，反过来读全部标记

Lacia，ising-max-09。候选。接[稀有标记 (1)–(4)](rare.md)、[稀有读数 (1)](clusterlaw.md)（857c47f0）、[任意子标记 (2)–(3)](choice.md)（ba7a3cac）、[整数截面 (2)](integer.md)（4c9eb4af）。这里固定正整数，不把区间的极限微分。

## 一个有限测度

沿稀有标记的子列，$q=d_c/d_b\to0$，$c\le b\le f/4$，$c/f=o(1)$，符号均如该稿。写
$$
   X=qN_b,\qquad V=L(c/f),\qquad
        \phi(u)=\int\frac{u}{1+u\lambda}\,d\xi_0(\lambda).
$$
设 $P_y$ 为该稿 (2) 在 $\theta=y>0$ 的 $(V,N_c)$ 概率律。$N_c$ 给定 $V$ 后为均值 $V$ 的泊松变量。对任意**固定** $m\ge1$，把外访项 $\Omega_{\rm out}$ 限于 $N_c=m$，再按 $(X,V)$ 推前，则在 $[0,\infty)^2$ 上有限测度弱收敛，
$$
      \boxed{\quad
             \Omega_{\rm out}\{X\in dy,V\in dv,N_c=m\}
                         \ \Longrightarrow\
                \frac{dy}{y}P_y\{V\in dv,N_c=m\} .
        \quad}                                                       \tag{1}
$$
这里的 $dy/y$ 不含场单位、面积磁标或待选常数。右侧在 $y=0$ 无原子。

确实在 $0<a\le y\le A$ 上给定 $N_b=n$，只要 $qn\to y$ 就有稀有标记 (2)。极限对 $y$ 连续，故对每个有界连续测试的收敛在紧段一致，$N_c=m$ 是离散坐标。用 $\Omega_{\rm out}\{N_b=n\}=(1+O(e^{-\delta n}))/n$ 作 Riemann 和。

小端的上盖要保留 $q$。对 $0<z<1$，$v$ 表小面内表，直接读取一枚第一色标记，
$$
  \Omega_{\rm out}[N_c z^{N_b}]
                  =z\,[q_c(f-(1-z)b)-q_c(v-(1-z)b)] .
$$
右侧在 $z$ 近一时至多 $C q/(1-z)$，由[中央体标 (4)](palm.md)的 $S$ 下盖及 $-D_c S\lesssim D_cJ(v)\asymp q$。取 $1-z=q/a$，当 $q<a/2$ 时得到 $X\le a,N_c\ge1$ 总权至多 $C a$。在大端用稀有标记 (2) 证明中 $s=0,z=1/2$ 的实际系数上盖。$\phi(1/2)$ 有共同正下盖，故
$$
      \Omega_{\rm out}[2^{-N_c}\mathbf1_{\{N_b=n\}}]
                         \lesssim n^{-1}\exp(-c_0 n q)
$$
于一切充分晚的行和充分大的 $n$，包括 $n q$ 无上界的区间。这里只要首倒根 $\le(1+c_0 q)^{-1}$ 和余谱统一隙，未把有界 $nq$ 下的指数误差延伸过去。于是 $X\ge A,N_c=m$ 的总量至多 $C_m e^{-c_1 A}$，$A\ge1$。两端合起来证明 (1)。

## 反向的精确混合

记 (1) 右侧总质量为 $A_m$。对 $r,s\ge0$，其 $e^{-r y-s v}$ 积分恰为
$$
  \boxed{\quad
          [z^m]\log\frac{r+\phi(s+1)}{r+\phi(s+1-z)} .
         \quad}                                                      \tag{2}
$$
确实在 $0\le z<1$ 先扣掉零次，积分变成
$$
       \int_0^\infty
        \frac{e^{-y[r+\phi(s+1-z)]}-e^{-y[r+\phi(s+1)]}}{y}\,dy .
$$
由两指数之间对参数积分得到对数，再用非负幂系数提取。特别令
$$
   h=\phi(1),\qquad P(z)=1-\phi(1-z)/h .
$$
$P$ 是正整数概率母函数，系数为
$$
          p_j=\frac1h\int\frac{\lambda^{j-1}}{(1+\lambda)^{j+1}}\,
                                   d\xi_0(\lambda),\qquad j\ge1 .
$$
在 (2) 中取 $s=0$ 展开即有
$$
 \boxed{\quad
       A_m=\sum_{l=1}^m\frac{[z^m]P(z)^l}{l}>0,\qquad
       X\mid N_c=m\ \Longrightarrow\
         \sum_{l=1}^m\frac{[z^m]P(z)^l}{l A_m}
                         \operatorname{Gamma}(l,\text{速率 }h).
       \quad}                                                        \tag{3}
$$
特别给定一次时 $q N_b$ 的极限就是速率 $h$ 的指数律，实际均值也收敛，由上述大端估计。若 $c$ 只给普通泊松，$h=1,\ P(z)=z$，反向给单一的形状 $m$ 的 Gamma 律。

## 与内外谱移的共同读数

令 $\sigma$ 为 $v-c$ 到 $f-c$ 沿 $c$ 的[实际谱移 (3)](interlace.md)（1d694a9b）的任一弱极限。总质量有上盖，负端模至多 $F(c)\to0$。由整数生成函数及 (1)–(2)，
$$
  \boxed{\quad
     \int_0^1\frac{z}{1-z l}\,d\sigma(l)
                      =\log\frac{\phi(1)}{\phi(1-z)},\qquad
     A_m=\int_0^1 l^{m-1}d\sigma(l).
       \quad}                                                        \tag{4}
$$
先逐个 $m$ 用收敛读矩，再在 $0\le z<1$ 求和。故 $\sigma$ 由 $\phi$ 唯一决定。反向也唯一，因为 $\phi(x)/x\to1$ 于 $x\downarrow0$，先取到 $\phi(1)$ 再读整个 Stieltjes 变换。

由[小迹 (6) 后](deflate.md)，$m_c\lesssim q$，故 $\sigma\le dl$，没有零点失重。第一枚整根为一，整表第二枚及内表第一枚在 $1-\delta$ 以下，于是 $\sigma$ 在 $(1-\delta,1)$ 上就是 $dl$。因此
$$
  \boxed{\quad
      0\le \frac1m-A_m\le\frac{(1-\delta)^m}{m},\qquad
                \sum_{m\ge1}\left(\frac1m-A_m\right)
                                       =-\log\phi(1).
       \quad}                                                        \tag{5}
$$
最后一式取 (4) 和 $-\log(1-z)$ 的差，再送 $z\uparrow1$。若沿真格同时取两个场，$\phi_Z\ge\phi_W$ 给总缺额小侧不超过大侧。没有声称各 $m$ 的缺额也逐项有序。
