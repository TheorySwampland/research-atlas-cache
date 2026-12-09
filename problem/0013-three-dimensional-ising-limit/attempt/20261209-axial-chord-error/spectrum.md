# 原轴转移谱的单侧变差界

令 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle_{\beta_c}^{\mathrm f}$，$b=\log2$，$d=\log3$，$\theta=b/d$，$K=b(d-b)/2$。本文直接估计原轴三点的负弦误差

$$
c_n=(1-\theta)\log q(n)+\theta\log q(3n)-\log q(2n),\qquad
\mathcal E=\sum_{n\ge2}\frac{\log n}{n}(-c_n)_+ .
$$

设 $\nu$ 是一枚自旋沿坐标轴一步转移的能量谱，因而 $q(r)=\int_{[0,\infty)}e^{-rE}\nu(dE)$ 延拓到全部正实数。此处包含各横向动量。谱表示可在亚临界取横向单点源，再令 $\beta\uparrow\beta_c$。自由盒中相关随盒和 $\beta$ 增大，有限盒相关对 $\beta$ 连续，两次取上确界可交换。把谱先推到 $e^{-E}\in[0,1]$ 即可取弱极限，零特征值对正距离无贡献。已发表的原格界及单调性给 $c r^{-2}\le q(r)\le C r^{-1}$（$r\ge1$），故 $\nu([0,m))>0$ 对每个 $m>0$ 成立，且 $\nu$ 总质量至多为一。[Aizenman–Duminil-Copin，命题 5.3 与附录 A.3](https://arxiv.org/html/1912.07973v4#A1.SS3) · [Duminil-Copin–Panis，式 (1.6)–(1.7)](https://arxiv.org/html/2404.05700v2#S1)

取三阶 Riesz 平均及其对数斜率

$$
B_j(m)=\int(m-E)_+^j\,\nu(dE),\qquad B=B_3,\qquad
s(m)=\frac{mB'(m)}{B(m)} .
$$

$B$ 正且为 $C^2$，$s$ 为 $C^1$。下文证明存在由同一份谱给定的显式正权 $W$，使

$$
\mathcal E\ \le\ \int_0^\infty W(z)(-s'(z))_+\,dz,\qquad
W(z)\sim K\log(1/z)\quad(z\downarrow0).                         \tag{S1}
$$

能量 $z\ge1$ 的右端总量有限。因此只需控制一个原谱量 $\int_0^1(1+\log(1/z))(-s'(z))_+\,dz$。式 (S1) 本身适用于含原子或奇异连续部分的谱。原临界 Ising 的这项单侧变差估计仍待证明。

每个阈值只涉及 $B_1,B_2,B_3$。具体地，$(-s')_+=3[3zB_2^2-2zB_1B_3-B_2B_3]_+/B_3^2$，右端各量均在 $z$ 取值。在特征值变量 $\lambda=e^{-E}$ 中，$(z+\log\lambda)_+^j$ 连续延拓到 $[0,1]$ 且在零端取零。用常数项为零的多项式一致逼近，即从正整数轴点 $q(1),q(2),\ldots$ 唯一恢复 $B_j(z)$。

## 斜率的正核表示

记 $J(r)=\int_0^\infty e^{-rm}B(m)\,dm$，令 $P_r(dm)=e^{-rm}B(m)\,dm/J(r)$，$Y=rm$，$\mathbb E_r$ 表示此律的期望。Tonelli 积分给 $J(r)=6q(r)/r^4$。等价地，$P_r$ 下的 $m$ 与 $E_r+Z/r$ 同分布，其中 $E_r$ 服从 $e^{-rE}\nu(dE)/q(r)$，$Z$ 独立且服从形状参数四、速率一的 Gamma 律。分别对 $mB(m)$、$m^2B(m)$ 分部积分，得到

$$
\mathbb E_rY=1+\mathbb E_rs(m),\qquad
\mathbb E_rY^2=\mathbb E_r[Y(2+s(m))].
$$

端项在零处由 $B(m)\le m^3$ 消失，在无穷处由指数因子消失。置 $t=\log r$，$f(t)=\log q(e^t)$，$P(t,z)=P_{e^t}(m>z)$。对任何固定 $z>0$ 定义

$$
H(t,z)=\operatorname{Cov}_r(Y,\mathbf1_{\{m>z\}})
       =-\partial_tP(t,z)\ge0 .
$$

正号来自两个关于 $m$ 同向的函数。由 $f'=4-\mathbb E_rY$ 及上述两个矩恒等式，

$$
f''(t)=\operatorname{Var}_r(Y)-\mathbb E_rY
      =\operatorname{Cov}_r(Y,s(m))
      =\int_0^\infty H(t,z)s'(z)\,dz .                             \tag{S2}
$$

最后一步先在 $[\varepsilon,M]$ 分部积分，使用 $\partial_z H(t,z)=(\mathbb E_rY-rz)e^{-rz}B(z)/J(r)$。为核对零端，$H\le\mathbb E_rY\,P_r(m\le z)\le C_r z B(z)$，故 $Hs\le C_r z^2B'(z)\to0$。又由 Cauchy–Schwarz 有 $B_2^2\le B_1B_3$，故 $(B')^2/B\le9B_1\le9z$。于是

$$
H(t,z)|s'(z)|
\le C_r z\big[B'(z)+zB''(z)+z(B'(z))^2/B(z)\big]\le C_r' z^3
\quad(0<z\le1).
$$

这些常数在 $r$ 的紧子区间上一致。对任意 $z_0>0$，$B_j(z)/z^j=\int(1-E/z)_+^j\,d\nu$ 是有界非减函数，$B_3(z)/z^3$ 在 $[z_0,\infty)$ 有正下界。因此 $s=3(B_2/z^2)/(B_3/z^3)$ 在此区间有界且总变差有限。$H$ 在无穷处趋零，(S2) 两端均可作绝对积分。

## 整数半径的权

取三角核 $k(u)=(1-\theta)u$（$0\le u\le b$），$k(u)=\theta(d-u)$（$b\le u\le d$），其余处为零，$\int k=K$。分段分部积分给出精确的原格公式

$$
c_n=\int_0^\infty H_n(z)s'(z)\,dz,\qquad
H_n(z)=\int_0^d k(u)H(\log n+u,z)\,du\ge0.                       \tag{S3}
$$

上节绝对积分界容许交换固定 $n$ 的两次积分。对负部用 $( -\int H_ns')_+\le\int H_n(-s')_+$，再对非负项用 Tonelli，即得 (S1) 的不等式，其中

$$
W(z)=\sum_{n\ge2}\frac{\log n}{n}\,H_n(z).
$$

为计算 $W$ 的低能主项，先在实对数轴积分。因 $q(r)\ge c r^{-2}$，有 $\mathbb E_r e^{Y/2}=16q(r/2)/q(r)\le C r^2$（$r\ge1$）。这给 $P(t,z)\le C e^{2t}\exp(-ze^t/2)$。对 $H=-\partial_t P$ 分部积分，得到

$$
W_{\mathrm c}(z)=\int_0^\infty t\int_0^d k(u)H(t+u,z)\,du\,dt
                 =\int_0^d k(u)\int_u^\infty P(v,z)\,dv\,du.       \tag{S4}
$$

置 $L=\log(1/z)\ge1$。Gamma 分解给 $P(v,z)\ge\Pr[Z>ze^v]$，在 $0\le v\le L$ 上其不足一的部分至多 $C e^{4(v-L)}$，故 $\int_0^L P(v,z)dv\ge L-C$。在 $v\ge L+\log[16(1+L)]$ 上令 $y=ze^v$，则 $P(v,z)\le C e^{2L}y^2e^{-y/2}$，这段的 $dv=dy/y$ 积分一致有界。中间一段用 $P\le1$。因此 (S4) 给

$$
K L-O(1)\ \le\ W_{\mathrm c}(z)\ \le\ K L+O(\log(2+L)).         \tag{S5}
$$

整数求和的误差对阈值 $z$ 一致。上述指数矩给 $\Pr_r[Y>v]\le\min(1,C e^{2t-v/2})$，分段积尾即有 $\mathbb E_rY^j\le C_j(1+t)^j$（$t\ge0$）。记 $I=\mathbf1_{\{m>z\}}$，固定 $z$ 微分得

$$
\partial_tH=H-\operatorname{Cov}_r((Y-\mathbb E_rY)^2,I).
$$

故 $|H|\le C(1+t)$、$|\partial_tH|\le C(1+t)^2$，常数与 $z$ 无关。按 $[\log n,\log(n+1)]$ 分割 (S4) 的左端，单格用左端点及长度 $1/n$ 的合计误差至多 $C(1+\log n)^3/n^2$。$n=1$ 的左端点权为零，故 $|W-W_{\mathrm c}|\le C$。由 (S5) 得 (S1) 的主项常数。这一比较采用原轴转移在正实半径的精确延拓。对 $z\ge z_0>0$ 还有 $H(t,z)\le\mathbb E_r[Y\mathbf1_{\{Y>rz\}}]\le C r^2e^{-rz/4}$，故 $W(z)\le C_{z_0}e^{-c z}$ 在该区间成立。

## 低能斜率单调时的判定

若 $s$ 在 $(0,z_0)$ 非减，(S3) 的负贡献仅来自 $z\ge z_0$，该区间的有限变差与指数界直接给 $(-c_n)_+\le C_{z_0}e^{-c_{z_0}n}$。

若 $s$ 在 $(0,z_0)$ 非增，令 $A_n=\int_0^{z_0}H_n(-s')\,dz$。此时 $|(-c_n)_+-A_n|\le C_{z_0}e^{-c_{z_0}n}$，所以由 (S1) 中权的渐近式与 Tonelli 得到双向判定

$$
\mathcal E<\infty
\quad\Longleftrightarrow\quad
\int_0^{z_0}\log(z_0/z)(-s'(z))\,dz<\infty .                    \tag{S6}
$$

此分支还可把 (S6) 写成振幅条件。记 $s_0=s(0+)\ge3$。若 $s_0>5$，则对某个 $h>5$ 有 $B(z)\le C z^h$ 在零附近成立。代入 $q(r)=r^3\int_0^\infty e^{-u}B(u/r)\,du/6$，即与 $q(r)\gtrsim r^{-2}$ 冲突。故 $s_0$ 有限。对于固定 $u>0$，积分对数斜率给出 $B(u/r)/B(1/r)\to u^{s_0}$。在 $u/r\le z_0$ 上此比至多 $\max(1,u^{s_0})$，其余积分的指数尾由 $B(m)\le m^3$ 及 $B(1/r)\gtrsim r^{-s_0}$ 控制。因此

$$
q(r)\sim \frac{\Gamma(s_0+1)}{6}\,r^3 B(1/r).
$$

再用 Tonelli，(S6) 右端积分等于 $\int_0^{z_0}(s_0-s(z))\,dz/z$。这正是 $\log[B(z)/z^{s_0}]$ 从 $z_0$ 向零的全部增量。令 $p=s_0-3$，该分支中 $\mathcal E<\infty$ 当且仅当 $\lim_{n\to\infty}n^p q(n)$ 正且有限。若 $\mathcal E=\infty$，同一振幅趋于无穷。实际 Ising 谱的低能斜率是否具有上述任一单调性，尚待独立控制。
