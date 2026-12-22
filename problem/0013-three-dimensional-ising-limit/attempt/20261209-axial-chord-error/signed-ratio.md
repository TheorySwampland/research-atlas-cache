# 用截止处的三个轴点上盖带号部分和

取三维最近邻、单位耦合、零场的临界无限自由态。记 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$，$b=\log2$，$d=\log3$，$\theta=b/d$，$K=b(d-b)/2$，$A=2\theta-1$，$B=3/4-\theta$。三个常数 $K,A,B$ 均为正。所估量为

$$
c_n=(1-\theta)\log q(n)+\theta\log q(3n)-\log q(2n),\qquad
E(N)=-\sum_{n=2}^N\frac{\log n}{n}c_n .
$$

置 $T=\log N$，$z_N=q(2N)/q(N)$，$J_N=q(N)q(3N)/q(2N)^2$。仅用已发表的正轴转移与临界多项式界，对所有 $N\ge2$ 有

$$
 E(N)\le C+K\log q(N)
   +T\left[A\log\frac{1}{z_N}
          -B\frac{q(3N)}{q(N)}\log J_N\right].                     \tag{1}
$$

$J_N\ge1$。在已发表的正则环及其保留的整段 $3\cdot2^j/4\le N\le2^j$ 上，$J_N\ge1+\eta$，而同一选尺还给 $q(3N)/q(N)\ge c$。因此第三个测点在这些截止处，从两点上盖中至少扣去 $c'\log N$。四端换源下，$J_N$ 也是交叉配对与嵌套配对的全连概率之比。上下两端的概率均在相同的四枚原格自旋站测量。[正轴转移，附录 A.3，及四端换源，§3.1](https://arxiv.org/html/1912.07973v4) · [正则环的共同选尺 (1)、(5)](regular-scale.md)

记 $p_*=\liminf[-\log q(N)]/\log N$。若 $p_*=3/2$，给定 $\epsilon>0$，每个充分大且 $z_N\ge\exp[-3K/(2A)]+\epsilon$ 的截止都有 $E(N)\le-c_\epsilon\log N$，其中 $\exp[-3K/(2A)]=0.4471078\ldots$。这一判别只用 (1) 丢掉行列式后的上盖及下指数的定义。

## 正轴转移的带号估计

以 $F(r)=\int e^{-rm}\nu(dm)$ 表示原轴转移，使 $F(n)=q(n)$，记 $f(t)=\log F(e^t)$。三角核 $k$ 支撑在 $[0,d]$，在 $[0,b]$ 上为 $(1-\theta)u$，在 $[b,d]$ 上为 $\theta(d-u)$。令 $M(t)=\int_0^d k(u)f(t+u)\,du$，则 $M''(t)=(1-\theta)f(t)+\theta f(t+d)-f(t+b)$。遍及全段的带号分部积分给

$$
 E(N)=C_F+M(T)-T M'(T)+O((1+T)^2/N).                              \tag{2}
$$

确实，转移对数凸性及公开下盖 $q(n)\gtrsim n^{-2}$ 给 $|f(t)|+|f'(t)|\le C(1+t)$。对导数可用 $-r(\log F)'(r)\le2\log[F(r/2)/F(r)]$。所以 $M''$ 与其一阶导数都是 $O(1+t)$。在 $[\log n,\log(n+1)]$ 上把 $tM''(t)$ 取左端点、区间长取 $1/n$，误差为 $O((1+\log n)^2/n^2)$。求和的误差收敛到一常数，连同截止格的费用便得 (2)。$F$ 非增给 $M(T)\le K\log F(N)$。[临界两点的公开多项式界](https://arxiv.org/html/2404.05700v2#S1)

令 $w(v)=k(\log v)$，$g(v)=-N(\log F)'(Nv)$，$V(v)=N^2\operatorname{Var}_{Nv}(m)$，其中概率倾斜为 $e^{-Nvm}\nu(dm)/F(Nv)$。在 $1\le v\le3$，$-g'=V\ge0$，且 $-M'(T)=\int_1^3 w(v)g(v)\,dv$。写

$$
 L=\log\frac{F(N)}{F(2N)},\quad
 D=\log\frac{F(N)F(3N)}{F(2N)^2},\quad
 \rho=\frac{F(3N)}{F(N)}.
$$

$L=\int_1^2g$，$L-D=\int_2^3g$，故 $0\le D\le L$。置 $\tau(v)=\min(v-1,3-v)$ 和 $P(v)=A\min(v-1,1)-\int_1^v w(s)\,ds$。对 $j>0$ 两次分部积分有 $\int_1^3 v^{j-1}w(v)\,dv=[(1-\theta)+\theta3^j-2^j]/j^2$。取 $j=1,2$ 给 $\int_1^3w=A$、$\int_1^3P=B$。把 $g(v)=g(3)+\int_v^3 V(s)\,ds$ 代入，得

$$
 A L+M'(T)=\int_1^3 P(v)V(v)\,dv,\qquad
 D=\int_1^3\tau(v)V(v)\,dv.                                        \tag{3}
$$

$P/\tau$ 在 $[1,2]$ 的内部等于 $A$ 减去递增的 $w$ 在 $[1,v]$ 上的均值，在 $[2,3]$ 的内部等于递减的 $w$ 在 $[v,3]$ 上的均值。两式在 $2$ 相接，故该比非负、非增。$F(Nv)V(v)$ 也非增，因为它等于 $\inf_a\int(Nm-a)^2e^{-Nvm}\nu(dm)$。以 $\tau(v)\,dv$ 为概率测度，对这两个同向函数用协方差非负，并用 $F(3N)\le F(Nv)\le F(N)$，即得 $\int PV\ge\rho B D$。代回 (2)–(3) 证明 (1)。所有 $F$ 的连续半径只在证明中出现。

同一组三个测点还给另一项显式扣减。若 $L>0$，置 $y=D/L$ 和 $H_0(y)=y-(3-y)\log[3/(3-y)]$。则

$$
 -M'(T)\le A L-\max\{B\rho D,\ \theta L H_0(y)\},\qquad
 H_0(y)\ge y^2/6\quad(0\le y\le1).                                \tag{4}
$$

在 $[1,2]$，递增的 $w$ 与递减的 $g$ 给 $\int wg\le L\int w$。在 $[2,3]$ 则 $0\le g\le g(2)\le L$ 且 $\int g=L-D$。将这段质量以高度 $L$ 全放在 $[2,3-y]$ 上只会增加与 $w$ 的积分，因为 $w$ 递减。相对 $A L$ 至少扣去 $L\int_{3-y}^{3}w=\theta L H_0(y)$。由 $\log(3/v)\ge(3-v)/3$ 得末式。$L=0$ 时 $g$ 与 $D$ 都为零，第二项按零计。

## 原磁质量谱在全部截止的严格扣减

仓内手稿为原模型给出 $H(r)=\int e^{-rm}\rho_{\rm mag}(dm)$，使 $H(n)=4\pi n q(n)[1+O(n^{-1/2})]$，且 $H(2n)/H(n)$ 有一致正下界。这两项输入仍待独立复核。写 $x_N=2z_N$，则存在 $c,C>0$ 使全部充分大整数 $N$ 同时满足

$$
 E(N)\le C+K\log[Nq(N)]
   +T\left[A\log\frac1{x_N}
       -3B\frac{q(3N)}{q(N)}\log\frac{3J_N}{4}\right],             \tag{5}
$$

$$
 E(N)\le C+K\log[Nq(N)]
   +T\left[A\log\frac1{x_N}-c(1-x_N)^2\right].                    \tag{6}
$$

在 (2) 改取 $F=H$。给 $\log q(n)$ 加 $\log(4\pi n)$ 不改变任何 $c_n$，剩余的 $O(n^{-1/2})$ 对原权的绝对费用有限。原磁谱的 $L,D,\rho$ 分别为 $\log(1/x_N)+O(N^{-1/2})$、$\log(3J_N/4)+O(N^{-1/2})$、$3q(3N)/q(N)+O(N^{-1/2})$，而 $D\ge0$、$L,D$ 有界且 $\rho\ge c_0>0$。因此以原轴点代入 (1) 的费用为 $O(TN^{-1/2})$，涵盖 $3J_N/4$ 略低于一的情形。原磁谱的统一倍尺方差界给 $D\ge c_1[1-H(2N)/H(N)]^2$。该平方与 $(1-x_N)^2$ 的差为 $O(N^{-1/2})$，故同一费用也支付 (6)。[磁质量谱、全尺度比较与方差证明 (1)–(3)](three-radius.md)

边际 $p_*=3/2$ 时，令 $x_0=\exp[-K/(2A)]=0.7646642\ldots$。存在模型常数 $\epsilon,\delta>0$，使全部充分大 $N$ 满足

$$
         x_N\ge x_0-\epsilon\quad\Longrightarrow\quad
         E(N)\le-\delta\log N.                                     \tag{7}
$$

事实上 $\limsup\log[Nq(N)]/T=1-p_*=-1/2$。在 $x\ge x_0$ 上，$A\log(1/x)\le K/2$，等号只在 $x=x_0$ 成立，而此处 (6) 的平方扣减严格为正。因 $x_N$ 一致有正下界且至多为 $2$，连续性将这个严格间隙扩展到 $x_0-\epsilon$。同证，只要有固定的 $p_*\ge1+\eta$，用 $\exp[-\eta K/A]$ 代替 $x_0$ 即得相应结论。仓内由原反泡四点下界与 Coulomb 刚性得到的严格幂估计保证存在这样的模型 $\eta>0$。[原临界两点的严格幂界、输入与复核状态](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md)

因此用上述仓内输入后，每个有 $E(N)>0$ 的充分大截止都满足 $q(2N)/q(N)\le b_0$，其中 $b_0<1/2$ 固定。原振幅 $a_N=N^{3/2}q(N)$ 及其二倍比 $d_N=a_{2N}/a_N$ 在同一截止享有已知的 $d_{2N}\ge d_N^2/\sqrt2+\epsilon_{b_0}$。[同一入口的原尺度估计 (Y4a)](../20261209-relative-annulus-gain/record-profile.md)

## 正部分和截止处的两端条件键

令 $p_{\rm FK}=1-e^{-2\beta_c}$。在原自由 FK 态给定 $0\leftrightarrow je_1$ 后，从两端各沿 $+e_1$ 伸出一条单位键，两枚开键指示的条件协方差记为 $C_\parallel(j)$。两端都改沿 $+e_2$ 时记为 $C_\perp(j)$。再采用原模型一、二阶格差估计，存在 $\kappa>0$，对每个充分大且 $E(N)>0$ 的截止，在整段 $N\le j\le3N$ 同时有

$$
 \left(\frac{2j}{p_{\rm FK}}\right)^2 C_\perp(j)\ge1+\kappa,\qquad
 -\left(\frac{2j}{p_{\rm FK}}\right)^2 C_\parallel(j)\ge1+\kappa. \tag{8}
$$

在这些截止，(7) 及其严格幂版本给 $1-H(2N)/H(N)\ge\delta_0>0$。原磁谱在 $N$ 处的倾斜律于是使 $Y=Nm$ 在两个固定区间 $[0,a/2]$、$[a,b_1]$ 各有至少 $\lambda>0$ 的质量。具体地，取 $1-e^{-a}=\delta_0/2$，由 $E_N(1-e^{-Y})\ge\delta_0$ 知 $\Pr_N(Y\ge a)\ge\delta_0/2$。用 $E_Ne^{Y/2}=H(N/2)/H(N)\le C$ 选定有限 $b_1$ 保住后段。记原磁谱的倍尺下盖为 $d_0>0$，则 $E_Ne^{-kY}\ge d_0^{\lceil\log_2(k+1)\rceil}$。选足够大的固定整数 $k$，使 $e^{-ka/2}$ 小于这个下界的一半，保住前段。半整数半径所需的倍尺比较由单调性和整数的固定倍数比较得到。

从 $N$ 倾斜至 $j\in[N,3N]$，在两段上的新旧密度比均至少为 $e^{-2b_1}$。因此 $jm=(j/N)Y$ 的均值有一致正下界，方差由两段的间隔及两份独立抽样也有一致正下界。两端原键的逐点公式给 (8) 左侧分别等于 $1+E_j(jm)+O(j^{-1})$、$1+\operatorname{Var}_j(jm)+O(j^{-1})$。前一量还由倍尺界一致上盖。因而有固定 $0<\lambda_0<1$，使同一批 $N,j$ 满足

$$
 \left(\frac{2j}{p_{\rm FK}}\right)^2
       [C_\perp(j)+C_\parallel(j)]
 \le (1-\lambda_0)
       \left[\left(\frac{2j}{p_{\rm FK}}\right)^2C_\perp(j)-1\right].
$$

扣去库仑系数一后，轴键仍支付横键余量的固定份额。将上式按 $k(\log(j/N))/j$ 在 $N<j<3N$ 求和就上盖同一三距离的 $-c_N$，格差总误差为 $O(N^{-1})$。这些截止上余下的比例尚未给出 $[E(N)]_+=o(\log\log N)$。[两端条件键的精确恒等式、三角权及格差估计 (1)–(4)](bond-response.md)

## 截止处尚缺的原键估计

有一项仅用真实 FK 单键就能读出的差，能精确定位 (8) 尚余的费用。记 $p=p_{\rm FK}$，令 $\pi_j$ 是给定 $0\leftrightarrow je_1$ 后，从 $je_1$ 向 $(j+1)e_1$ 外伸的键的开率。Edwards–Sokal 恒等式给 $2\pi_j/p-1=q(j+1)/q(j)$。在 $t=\log j$ 的网格上对 $\log q(j)$ 作分段线性插值 $f_{\rm lin}(t)$，写

$$
 a_j=\frac{-\log(2\pi_j/p-1)}{\log(1+1/j)},\qquad
 \bar a(t)=\frac1K\int_0^d k(u)\,a_{\lfloor e^{t+u}\rfloor}\,du .
$$

固定 $t_0=\log2$，存在常数 $C$ 使 $T=\log N$ 时

$$
 \frac{E(N)}K=C+T\bar a(T)-\int_{t_0}^T\bar a(s)\,ds
                  +O((1+T)^2/N).                                    \tag{9}
$$

事实上在每个对数单元 $f'_{\rm lin}=-a_j$。由正转移及多项式下盖，$f_{\rm lin}(t)-\log F(e^t)=O((1+t)e^{-t})$。三角核和其一阶弱导数均可积，故更换这两种插值，在 (2) 的 $M-TM'$ 上至多花 $O((1+T)^2e^{-T})$。三角平均插值的导数恰为 $-\bar a$，对它再积分便得 (9)。至此只用了已发表的输入及单键恒等式。

在前述仓内的一、二阶格差和全尺度比较下，$a_j=(2j/p)^2 C_\perp(j)+O(j^{-1})$，$K^{-1}M(T)=\log q(N)+O(1)$。因此也有完全以同一长连接的横键协方差读出的形式

$$
 \frac{E(N)}K=\log[N^{3/2}q(N)]
     +T\left[\frac1K\int_0^d k(u)
           \left(\frac{2j}{p}\right)^2 C_\perp(j)\,du-\frac32\right]
     +O(1),\qquad j=\lfloor Ne^u\rfloor .                           \tag{10}
$$

所缺的原格控制可以表成 $\bar a(T)-T^{-1}\int_{t_0}^T\bar a(s)ds$ 的正向偏差。先求和再取正部的端点判据只需其正部为 $o(\log T/T)$。采用原四点区间估计后，上极限系数严格小于 $89/390$ 也足够。式 (8) 在正的截止给出两方向各自的严格余量，现有输入尚不能把末端的条件开率与这段历史以所需精度比较。[原键换源及格差 (2)–(4)](bond-response.md) · [带号检验 (1)](signed-endpoint.md) · [放宽后的上极限系数 (B1)](signed-block.md)
