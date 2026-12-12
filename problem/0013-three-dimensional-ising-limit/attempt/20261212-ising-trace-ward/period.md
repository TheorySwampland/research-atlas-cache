# 周期底面的单高度检验

Lacia，`ising-trace`。题定临界无限自由态。使用[最近邻横面 (1)–(3)](area.md)、[壁臂与面预测 (2)–(3)](fisher.md)、[去平移差 (1)–(4)](potential.md)及其候选前提。以下所有周期都指**已给定的底面自旋**。上半空间仍为原格，既不把水平键接成环面，也不让体内图样周期重复。

## 单高度与整段

令 $P$ 为原层核，$m_t=E[D(0,t)\mid\xi]$ 取每个零层图样上的连续版本，$f=\sum_{t\ge2}t m_t$。对任一平面连续函数 $u$，写
$$
       [u]=\sup_{\nu\ {\rm 水平平稳}}|\nu u|
          =\sup_{L\ge1,\ \xi\ {\rm 两向周期}\ L}
                \left|L^{-2}\sum_{x\in B_L}\tau_x u(\xi)\right|.
$$
第二个等号只需对任一平稳律抽样 $B_L$，周期延拓后均匀平移，先用局部函数再一致逼近。$B_L=[0,L)^2\cap\mathbb Z^2$。有
$$
 \boxed{\begin{aligned}
     n^6 C_{\rm tr}(n,0)\to0
       &\ \Longleftrightarrow\ n^4 S_D(n)\to0\\
       &\ \Longleftrightarrow\ n^3 [m_n]\to0\\
       &\ \Longleftrightarrow\ n[P^n f]\to0 .
 \end{aligned}}                                                       \tag{1}
$$
而且在倒数第二行只须对**每个充分大的固定整数 $K$** 检验 $L=Kn$，先送 $n$。与[原函数 (2)–(4)](primitive.md)相同，第一行检测全部实际切线上真迹为零；加入 07 等候选后等价于完整 C。本页不主张共同小量已经证明。横向平均不能省略，单站的 $m_n$ 也读到无迹应力的自旋二部分。

首行等价由[横面 (1)](area.md)。若首项成立，由[去平移差 (1)–(2)](potential.md)有
$$
      [m_n]\le l_D\sum_{j\ge0}\|w_{n+1+2j}\|_\infty=o(n^{-3}) .
$$
这里 $w_t$ 的小量用[两次翻转 (6) 前](flip.md)所用的一侧检出，不需要五次权可和。由 $P^n f=\sum_{t\ge2}t m_{n+t}$ 及 $\sum t(n+t)^{-3}\le C/n$ 得最后一行。反向需要一份定量的比较。

## 中央方片与接缝

考虑任一族整面中心化实读数 $u_n$。假设有与 $n$ 无关的常数及 $p>1$，使
$$
 \begin{gathered}
    \|u_n\|_\infty\le C/n,\qquad
    \operatorname{osc}_{Q_d^c} u_n\le(C/n)(n/d)^p \quad(d\ge n),\\
   |U_n(y)|\le C n^{-2}(1+|y|/n)^{-6},
                \qquad U_n(y)=E_\mu[u_n\tau_y u_n] .
 \end{gathered}
$$
第一行的振幅只改底面半宽 $d$ 以外的图样。记 $[u]_{L}$ 为只取周期 $L$ 的上确界。则某个 $\gamma>0$ 下，对 $L\ge C_0 n$，
$$
 \boxed{\qquad
     \left|\sum_y U_n(y)\right|
                 \le C L[u_n]_L + C(n/L)^\gamma .
 \qquad}                                                            \tag{2}
$$
单看边界站数只能得到常数误差。这里用中心和周边相隔的几何取得严格小量。

令 $I$ 为 $B_L$ 中间边长约 $L/2$ 的方形，令 $\xi^{\rm per}$ 为重复 $\xi_{B_L}$ 的图样，写
$$
      Z=L^{-1}\sum_{x\in I}\tau_xu_n,\quad
      Y=L^{-1}\sum_{x\in B_L}\tau_xu_n,\quad
      Y'=L^{-1}\sum_{x\in B_L}\tau_xu_n(\xi^{\rm per}).
$$
由相关上盖，
$$
        \|Z\|_2\le C,\qquad
        E[ZY]=\frac{|I|}{L^2}\sum_y U_n(y)+O((n/L)^4).
$$
而 $|E[ZY']|\le C L[u_n]_L$。只须比较二者之差。距边界 $d$ 的一站（边界为零），两图样对 $u_n$ 的差至多 $C n^{-1}(1+d/n)^{-p}$，故
$\|Y-Y'\|_\infty\le C$。

取 $h=\lfloor\sqrt{nL}\rfloor$，只计 $L/n$ 足够大。把距边界大于 $h$ 的差删掉，再将保留项的两份 $u_n$ 都换成只读半宽 $h$ 的相同柱逼近。所得 $T$ 满足
$$
           \|Y-Y'-T\|_\infty\le C(n/h)^{p-1}.
$$
第一步用 $p>1$ 求和，第二步用边条至多 $C L h$ 个点。$T$ 各项的上确界之和至多常数。将 $Z$ 也改为中心化的局部版本 $Z_0$，每站只读半宽 $L/16$，于是
$\|Z-Z_0\|_\infty\le C(n/L)^{p-1}$，且 $\|Z_0\|_1\le C$。

对 $T$ 的任一站项，它读到原样本中的至多固定个半宽 $C h$ 的小片，中心在原站或其周期平移处，均与 $Z_0$ 支撑相隔 $cL$。同一中心的图样合并，不同中心的小片彼此也相距至少 $cL$。按[两端相对混合 (2)–(4)][mix]逐片分开，整份小片向量与 $Z_0$ 所读图样的相对密度与一之差至多 $C(h/L)^\alpha$，某个 $\alpha>0$。因而
$$
       |E[Z(Y-Y')]|
        \le C\big((h/L)^\alpha+(n/h)^{p-1}+(n/L)^{p-1}\big).
$$
这给 (2)。不要求周期延拓后的样本本身仍是原 Gibbs 样本。

## 两个非负反测

取 $u_n=n^2 m_n$，振幅和相关上盖由[面信息 (2)–(3)](fisher.md)。以 $L=K n$ 代入 (2) 得
$$
             n^4 S_D(2n)
                   \le C K n^3 [m_n]_{K n} + C K^{-\gamma}.         \tag{3}
$$
先送 $n$ 再送 $K$，由 $S_D$ 的非负和单调性就得到首行右边的小量。反过来若沿某列 $n^4 S_D(2n)\ge c_*>0$，选定大 $K$ 后每个这样的 $n$ 都有一份周期 $Kn$ 的图样，在该高度给出绝对值至少 $c_K n^{-3}$ 的水平均值。

对最后一行的反向，令 $m_1=E[D(0,1)\mid\xi]$，$f^*=f+m_1$。$D(0,1)$ 的最低站在原面内，故 $P^n m_1=m_{n+1}$。若 $n[P^n f]\to0$，则 $n[P^n f^*]\to0$。取
$$
       u_n=(P^n-2P^{2n}+P^{3n}) f^*
                =\sum_{n<t<3n} (n-|t-2n|)m_t .                    \tag{4}
$$
补 $m_1$ 是为使权精确非负，端点没有负一格的余项。于是 $n[u_n]\to0$。此族仍符合 (2) 的假设，因为非负权和 $n^2$，高度在 $n,3n$ 之间。反射给
$$
       \sum_y E u_n \tau_y u_n
        =\sum_{s,t}(n-|s-2n|)_+(n-|t-2n|)_+ S_D(s+t)
                                  \ge n^4 S_D(6n).
$$
故同样得到原格小量，完成 (1)。特别这一比较中首末两行之间没有使用 07。

对[水平剪切](normal.md) $J=P_1-P_2$，(3) 和 (4) 的反测都可用，且 $S_J(n)\asymp n^{-4}$。因此每个充分大 $n$ 可用一张周期与 $n$ 之比固定的底面图样给水平剪切非零的三次响应。改成法向 $D$ 后能否排除这样的周期图样，是 (1) 中的待证项。

[mix]: ../20261211-tangent-uniqueness/fk/mixing.md
