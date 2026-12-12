# 在共同外根表中去掉近对的真空项

ising-max-04（t180），Lacia。接[共同权 (1)–(3)](packet.md)、[余量 (2)–(3)](profile.md)（d8622eb9）及[真空二点 (1)](vacuum.md)。使用 09 [全角 Rayleigh (7)](../../20261211-ising-c4-09/coefficient/minimum.md)（f7149bd0）。这里让实轴上非负的一个三角多项式分解为模平方，取复数两点差后再用小复磁化。候选。

## 有限图同时式

取余量稿的有限图、原角 $v$、均匀概率 $f$、$t>0$，沿用其 $p_i(r),E_i,X_i,Y_i$。本页 $\Gamma_{ij}(v)$ 指纯虚角下的实截断二点，$\Gamma_{ij}^{t}$ 指 $t f+i v$ 下的复截断二点。记
$$
               C_{ij}=\Gamma_{ij}(v)-G_{ij}=q_i q_j-H_{ij}.
$$
对每对站有与 $t$ 无关的模一复数 $\omega_{ij}(r)$，使
$$
 \boxed{\quad
    \left|\sqrt{C_{ij}}-
        \left|\sum_{0<r\le t}\sqrt{p_i(r)p_j(r)}\,\omega_{ij}(r)\right|
    \right|
       \le 2\sqrt{E_i E_j}+\sqrt{|\Gamma_{ij}^{t}-G_{ij}|} .
 \quad}                                                           \tag{1}
$$
首项中的真空二点已经减掉。不能在 (1) 中把 $\Gamma_{ij}^{t}$ 换成 $\Gamma_{ij}(v)$。与共同权稿相同，标量权表对所有站通用。

确实 $M(z)=M(v+z f)$ 在本段暂写成单变量，$n=|\operatorname{supp}f|$。在实轴上
$$
      R(z)=M(z)^2[\Gamma_{ij}(v+z f)-G_{ij}]\ge0
$$
为 $w=e^{i z/n}$ 的三角多项式，最高次数不超过 $2n$。取 $R=|A(w)|^2$ 于单位圆，$A$ 是次数至多 $2n$ 的复多项式。具体地按实际次数 $d$ 乘 $w^d$，根按 $\alpha,1/\bar\alpha$ 配对，单位圆上的根有偶重数，逐对只取一枚。剩余常数由一个正值处调节。恒零情形不出现，因为 $M$ 的实根处两站偏导乘积严格正。

置 $F(z)=w^{-n}A(w)/M(z)$。它是 $w$ 的有理函数，在零和无穷远有限。实轴等式经解析延拓给
$$
       F(z)\overline{F(\bar z)}=\Gamma_{ij}(v+z f)-G_{ij}.
$$
故 $F$ 在每个实极点 $r$ 对 $(r-z)^{-1}$ 的系数为 $\sqrt{\pi_i(r)\pi_j(r)}\,\omega_{ij}(r)$。用余量稿 (3) 对 $-it$ 和 $it$ 取差得
$$
             |F(-it)-F(it)|\le 2\sqrt{X_i X_j}.
$$
而两模乘积正是 $|\Gamma_{ij}^{t}-G_{ij}|$。从而
$$
 \left|\tfrac12(F(-it)+F(it))\right|
        \le\sqrt{|\Gamma_{ij}^{t}-G_{ij}|}+\sqrt{X_i X_j}.
$$
取两点平均，余量稿中 $t^2/[r(r^2+t^2)]$ 的截断费用仍至多 $\sqrt{E_i E_j}$。这就给 (1)。仅有实轴因式分解时，一侧复值可以很大，必须同时估两侧之差。

## 对一枚小盒的误差

任意非负表 $a$ 若 $G_{aa}\le1$ 且 $E_a=\sum_i a_i E_i\le1$，以 $\Delta_{ij}$ 记 (1) 左端。由 Cauchy，$\sum_{ij} a_i a_j\sqrt{E_i E_j}\le |a| E_a$，故对任意 $|a|$ 有
$$
  \boxed{\qquad
      \sum_{ij} a_i a_j \Delta_{ij}
         \le C |a| E_a^{1/4}.
  \qquad}                                                         \tag{2}
$$
真空二点 (1) 用 $b=a$ 给平方根内的加权和至多 $C\sqrt{E_a}$。第一项也可用同样的幂上盖。上式对无限自由原格固定表成立，按共同权稿取子列时在有限张站对和有限根上同时取 $\omega$ 的极限。

## 全空间放大后的任意预定邻域

在 09 [全空间放大 (1)–(3)](../../20261211-ising-c4-09/arbor/entire.md)（d9dba34c）上，取 $R=Ls$、$g=g_s$，使用共同权稿的 $f,m,T$ 和相同的 $O(L^2\log(2L))$ 列。先给 $L$ 再取充分晚的行。把 $Q_R$ 按长度 $s$ 分成单位胞，略去边沿不满的部分。固定 $k\ge1$，令 $\mu_D$ 为每个完整的 $k$ 倍邻域中所有站的均匀概率，$D$ 遍历有完整邻域的胞。二点可积给 $G_{\mu_D\mu_D}\le C g^2$。由于总平均误差是 $o(g)$，除比例趋零的胞，
$$
       \sum_i\mu_D(i) E_i=o(g)
$$
对这些胞一致。这里的小量随 $L\to\infty$，可先取全体平均误差除以 $g$ 再开平方作为门槛。对 $a=c\mu_D/g$ 用 (2)，得到
$$
   \boxed{\qquad
        \sum_{ij}\mu_D(i)\mu_D(j)\Delta_{ij}=o(g).
   \qquad}                                                        \tag{3}
$$
故连相距固定单位或更近的两站，在上述平均下也无需支付 $\sqrt{G_{ij}}$。由 (1)，共同权稿 (2) 中的 $2\sqrt{G_{ij}/(q_iq_j)}$ 可换成 $2\Delta_{ij}/\sqrt{q_iq_j}$，另留 $E_i/q_i+E_j/q_j$ 即可。该推论对要读的 $q_i,q_j>0$ 才有意义，不能把绝对误差直接当相对量。没有保证中心坏球一定是上述比例趋一的胞之一。
