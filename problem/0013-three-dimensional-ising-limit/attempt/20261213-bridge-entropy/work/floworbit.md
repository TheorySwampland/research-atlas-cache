# 真实位置的圆周转动和零双迹分支的调和级数障碍

## 1　结论

接[回归差波](return.md)与[逐轨道质心](../../20261213-single-source-dynamics/work/centroid.md)，保留各自列出的上游候选前提。仅针对零双迹分支 (Z+)，即一条题定实际临界轨道满足
$$
       G_X\equiv0,\qquad \inf_t b(\sigma_tX)\ge b_*>0 .
$$
用真实增广数据，$T X=X[2]=\sigma_{\log2}X$。$P$ 是横向位置的居中概率，$r=\Lambda=\sqrt{P(x^2)}$。沿用回归差波的 $v_R$ 和 $w=v_1-v_2$，$\mathbb E_w$ 是共同谱上按波的平方范数积分，不除以 $\|w\|^2$。以下均为纸面候选。

在每个 $r>0$ 的谱点，取圆周角 $\theta=2\arctan(x/r)$。定义
$$
        \widehat P(\varphi)=
             P\left(\frac{r^2+x^2}{2r^2}\varphi(\theta)\right).
$$
这是概率，且 $\widehat P(e^{i\theta})=0$，由二阶矩和居中直接算出。取回归差波 (3) 的 $\eta$，固定 $0<\gamma<2\eta$，置
$$
 d\nu_X=\mathbb E_w[(r^{-1-\gamma}+r^{-1+\gamma})d\widehat P],
 \qquad
 d\overline\nu_X=\sum_{j\in\mathbb Z}2^{-c|j|}d\nu_{T^jX},
 \qquad c=\gamma/8.
$$
两者总质量一致有界。确实 $w$ 的 $r\le l$ 范数平方至多 $C l^{1+2\eta}$，长端有指数尾，且 $r=0$ 无质量。在质心稿 (4) 固定 $\tau>0$，令
$$
 \begin{split}
     A_i&=\{(\tau/4)2^{-i}\le|\theta|\le 2^{1-i}\},\qquad i\ge0,\\
     F_i(X)&=2^i\overline\nu_X(A_i),\\
     B_n(X)&=1+\sum_{i\ge0}2^{-c|i-n|}F_i(X),\qquad n\ge 2.
 \end{split}                                                       \tag{1}
$$
$B_n$ 可无穷。角窗只测同一位置概率的形状。后面的式 (9) 说明为什么用这个坐标。

**定理。** 沿任何 (Z+) 轨道，一致有
$$
      \boxed{\qquad
      \sum_{n\ge2}\frac{1}{n+B_n(T^n X)}\le C .
      \qquad}                                                      \tag{2}
$$
因而对任一支在 (Z+) 上的伸缩不变概率 $\pi$，有
$$
      \int\sum_{n\ge2}\frac{1}{n+B_n(X)}\,d\pi(X)\le C .
$$
特别，对 $\pi$ 几乎处处同一枚 $X$，
$$
 \boxed{\qquad
      \sum_{i\ge2}\frac{F_i(X)}{i^2(\log i)^2}=\infty,\qquad
      \limsup_{i\to\infty}\frac{F_i(X)}{i\log i}=\infty .
       \qquad}                                                     \tag{3}
$$
等价的第一式为
$$
 \int_{0<|\theta|<e^{-e}}
       \frac{d\overline\nu_X(\theta)}
       {|\theta|\,(\log(1/|\theta|))^2
                   (\log\log(1/|\theta|))^2}=\infty .
                                                                    \tag{4}
$$
可用 $\int\nu_Xd\pi$ 取代 (3)–(4) 的 $\overline\nu_X$，并保留加 $n$ 的倒数和有限。若增广轨道本身以 $m\log 2$ 为周期，$m$ 正整数，则 **每个相位** 都成立 (3)–(4)，无需取回归概率。一般周期 $P_0>0$ 时，可直接改用匹配周期的差波 $v_1-v_{\exp(P_0)}$ 和同底数的网格，仍是逐相位结论。

与质心稿 (6) 的一次抽样相比，此处先减掉真长度零端唯一方向，角度随谱点改变，获得的发散多承受一个对数因子。$w$ 的小长度余幂刚好允许对全部真长度档求和。[高自旋障碍](spin.md)用到对小复幂调制后的自旋图，此处所有检验量均可只从同一实差波的共同位置谱读取。

## 2　从每一片真长度读到角度

在 $X$ 上固定 $P_*=P\{\tau\le|x|\le1\}$。写
$$
 \begin{aligned}
    I_i&=\{2^i<r\le 2^{i+1}\},\quad
    w^{(k)}=v_{2^k}-v_{2^{k+1}},\\
    Z_n&=\|P_*^{1/2}\mathbf1_{r\le2^n}\zeta_X\|^2,\qquad
    d_i=Z_{i+1}-Z_i .
 \end{aligned}
$$
$\zeta_X$ 为全偶应力首项。由质心稿 (3)–(4)，$Z_n$ 非减，$Z_n\le C2^n$，$n\ge0$ 时 $Z_n\ge c_0>0$，并且
$$
      \langle\zeta_X,P_*v_{2^n}\rangle=0 .
$$
这些正交只用一次抽样。差波的换元是 $w^{(k)}=2^{k/2} w_{T^kX}$ 拉回，$r$ 与 $x$ 同除以 $2^k$，故圆周角不变。

当 $i\ge0$，$I_i$ 内若 $\tau\le |x|\le1$ 则 $\theta\in A_i$，且 $P_*\le2\widehat P(A_i)$。在 $T^kX$ 的单位下 $r\asymp 2^{i-k}$。于是
$$
 \boxed{\quad
    \|\mathbf1_{I_i}P_*^{1/2}w^{(k)}\|^2
       \le C 2^{-\gamma|i-k|}\,2^i\nu_{T^kX}(A_i).
             \quad}                                               \tag{5}
$$
这里余量来自 $r^{\pm\gamma}$。既没有把 $P$ 的多次抽样塞进正交式，也没有用未截断角密度的点值。

记
$$
     e_{i,n}=\|\mathbf1_{I_i}P_*^{1/2}
                   (\mathbf1_{r\le 2^n}\zeta_X-v_{2^n})\|.
$$
在 $i<n$ 用 $k\ge n$ 的差望远镜求和，在 $i\ge n$ 用 $k<n$ 的差。前者利用在有限长度上 $v_{2^k}\to\zeta_X$，后者利用 $k\to-\infty$ 时 $v_{2^k}$ 的普通范数趋零。两处都有 $|i-k|=|i-n|+|k-n|$。由 (1)、(5)，对 $i\ge0$，
$$
       e_{i,n}
          \le C 2^{-\gamma|i-n|/2}\sqrt{F_i(T^nX)}
          \le C 2^{-c|i-n|}\sqrt{B_n(T^nX)} .                     \tag{6}
$$
第一步使用 $\nu_{T^kX}\le 2^{c|k-n|}\overline\nu_{T^nX}$，剩余几何和有限。$i<0$ 只需质心稿的局部逼近，给 $e_{i,n}\le C 2^{i/2} 2^{-\eta(n-i)}$。

## 3　用累积质量的负幂支付大跳

取 $m_n=\lceil3\log_2(n+2)\rceil$。在 $i\ge n+m_n$ 直接用 $v_{2^n}$ 的长端指数尾，配对误差至多
$C 2^n\sum_{j\ge m_n}2^{j/2}\exp(-c_1 2^j)=o(1)$。在 $i<0$ 由 (6) 后的估计，配对误差 $O(2^{-\eta n})$。故用正交及 $Z_n\ge c_0$ 吸收两处误差，对充分大的 $n$ 有
$$
      Z_n\le C\sqrt{B_n(T^nX)}
              \sum_{0\le i<n+m_n}2^{-c|i-n|}\sqrt{d_i}.            \tag{7}
$$
下文可略去 $B_n=\infty$ 的项。

称 $Z_{n+m_n}\le Z_n^{3/2}$ 的指标为好，先限 $Z_n>e$。在其余 $Z_n\le e$ 的情形，以 $Z_{n+m_n}\le e^{3/2}$ 定义好指标。坏指标在 $[2^j,2^{j+1})$ 内至多 $C(1+j)^2$ 个。为证此点取 $a_n=\log\log\max(e,Z_n)$，它非减且为 $O(1+\log(n+2))$。坏指标使 $a_{n+m_n}-a_n\ge\log(3/2)$。在该段求和，每份增量最多重叠 $C(1+j)$ 次。因此坏指标上的 $\sum 1/n$ 一致有限。

在好指标，凡 (7) 涉及的 $i$ 均有 $Z_{i+1}^{4/3}\le C Z_n^2$，这里用 $Z_n\ge c_0$。加权 Cauchy 得
$$
 \begin{aligned}
 \sum_{n\ {\rm 好}}\frac1{B_n(T^nX)}
    &\le C+C\sum_n\sum_{0\le i<n+m_n}
                  2^{-c|i-n|}\frac{d_i}{Z_{i+1}^{4/3}}\\
    &\le C+C\int_{Z_0}^{\infty} t^{-4/3}dt\le C' .
 \end{aligned}                                                     \tag{8}
$$
关键是分母保留了右端 $Z_{i+1}$，所以一次任意大的跳也不产生不可控的费用。补上坏指标即为 (2)。

用不变性及 Tonelli 即得固定起点的积分结论。取 (1) 中 $F_i$ 的 $\pi$ 平均时，用凸性
$1/(n+\mathbb E B_n)\le\mathbb E[1/(n+B_n)]$。平均后的 $\overline\nu_X$ 只是 $\int\nu_Xd\pi$ 乘固定常数。若周期为 $m\log2$，则 $\overline\nu_{T^nX}\le 2^{cm}\overline\nu_X$，可在 (2) 中直接换回起点。对任意周期改底数为 $a=\exp(P_0)>1$ 时，$r\in(a^i,a^{i+1}]$ 改取 $A_i=\{\tau a^{-i}/(2a)\le|\theta|\le 2a^{-i}\}$，$m_n=\lceil3\log_a(n+2)\rceil$，其余仅改几何和常数。相邻角环仍覆盖零点的去心邻域。

最后，若 $\sum_n 1/(n+B_n(X))<\infty$，用 $\sum_{n\ge2}1/(n\log n)=\infty$ 和 Cauchy 得
$$
       \sum_{n\ge2}\frac{n+B_n(X)}{n^2(\log n)^2}=\infty .
$$
分子中的 $n$ 和常数项各自可和。把 (1) 的卷积代回，用
$\sum_{n\ge2}2^{-c|i-n|}/(n^2(\log n)^2)\le C/[i^2(\log i)^2]$ 于 $i\ge2$，得 (3) 第一式。若 $F_i=O(i\log i)$，则 $B_n=O(n\log n)$，同倒数和有限矛盾，得第二式。各 $A_i$ 有界重叠并覆盖小角邻域，故第一式等价于 (4)。

## 4　混合交换子在圆上恰为平移

现在只取一枚 $X$，$Q=r^2$，$J=MS$ 是质量乘静止自旋，$Jw=0$。采用[一次抽样稿 (2)][pos]的实乘子混合式，按[回归差波第 2 节](return.md)同样作用于差波。对线性读数 $G_f=P(f)$、$G_g=P(g)$ 它的表达为
$$
       \mathcal B(G_f,G_g)=P(x f'g'-f'g-fg')
                                   +P(f')P(g)+P(g')P(f).
$$
对有限光滑复合读数按两槽导子延拓。形式地，
$$
 \mathcal B(Q,G_g)=P((x^2+Q)g'-2xg),\qquad \mathcal B(Q,Q)=0 .
$$
故对 $\varphi\in C^\infty_c(-\pi,\pi)$，有
$$
      \boxed{\qquad
           \mathcal B(Q,\widehat P(\varphi))
                         =2r\widehat P(\varphi').
              \qquad}                                             \tag{9}
$$
确实微分 $\varphi$ 前的权正好抵消 $-2xg$，而
$(x^2+r^2)\partial_x\theta=2r$。$r$ 自身对该导子不动。这里是作用在交换位置读数上的导子公式，不要求已构造旋转整个网的酉群。

精确的读法如下。取 $0\le\chi\le1$ 光滑紧支于正半轴，令
$$
  W_\chi(q)=\chi(q)(q^{-1-\gamma/2}+q^{-1+\gamma/2}),\quad
  q_N=P(x^2\psi(x/N)),
$$
其中 $0\le\psi\le1$ 在零附近为一且光滑紧支。以
$$
       F(q,x)=W_\chi(q)\frac{q+x^2}{2q}
                         \varphi(2\arctan(x/\sqrt q))
$$
为核，延零成紧支光滑函数。用有限张实光滑乘积之和 $F_a$ 在共同紧集连同二阶导数逼近 $F$。例如在较大矩形作周期 Fourier 逼近，再乘固定平台即可。记 $U_{N,a}=P(F_a(q_N,x))$，先固定共同谱点的 $q_N$ 只对 $x$ 积分。则有
$$
 \boxed{\quad
      \nu_X(\varphi')
       =\lim_{\chi\uparrow1}\lim_{N\to\infty}\lim_{a\to\infty}
           \Re\langle J q_N w,U_{N,a}w\rangle .
        \quad}                                                     \tag{10}
$$
固定 $N,a$ 取图与对偶配对。(10) 右侧在内层极限前是
$\tfrac12\mathbb E_w\mathcal B(q_N,U_{N,a})$，直接用一次抽样稿 (2) 的乘积式。固定 $N$ 先送 $a$，同一紧集支撑及一阶逼近足够。

送 $N$ 时把 $q_N$ 的内层变化和固定内层值时的变化分开。前者是
$\mathcal B(q_N,q_N)P(\partial_q F(q_N,x))$。
由[转动稿 (2) 及证明][tr]在 (Z) 下的严格位置尾，
$\mathbb E_w P(|x|^3)<\infty$。这里 $w_j$ 是该稿 $L_{\sqrt c}$ 的 $j$ 阶参数导数乘常数，第二个尺度只是固定换元。对 $q_N$ 的剖面 $f_N$，有 $|f_N|\le x^2$，$|f_N'|\le C|x|$。故 $\mathcal B(q_N,q_N)$ 受 $C P(|x|^3)$ 支配，逐点趋零。后者用 $F$ 的共同紧支，由 $C_\chi(1+Q)$ 支配，趋于 (9) 右边乘 $W_\chi(Q)$。这给出带 $\chi(Q)$ 的等式，再由第 1 节的可积性撤去。此处没有将 $JQw$ 直接当作普通向量。

## 5　只用一列振幅有界的角测试

取非负 $\psi_0\in C_c^\infty((-3,3))$ 在 $\tau/4\le|\theta|\le 2$ 上大于等于一，支离零点。取非负 $\psi_1\in C_c^\infty((1,2))$，积分与 $\psi_0$ 相同。对 $i\ge2$ 取原函数
$$
     \varphi_i(\theta)=\int_{-\pi}^{\theta}
                 [2^i\psi_0(2^i u)-\psi_1(u)]\,du .
$$
这是振幅与总变差均一致有界的紧支测试。把 (10) 的三个极限取完，记读数为 $D_i(X)$。由 (1)，
$$
       F_i(X)\le C+\sum_{j\in\mathbb Z}2^{-c|j|}D_i(T^jX).
$$
每个 $i$ 的右侧绝对可和，因为 $|D_i|\le C2^i$。故不能在回归概率下证明
$$
                 \int D_i(X)\,d\pi(X)\le C i\log i
                         \qquad(i\ge 2).
$$
即使只在上方成立也同 (3) 的概率平均版矛盾。对周期匹配的差波，每一相位本身都不能满足这个上盖。这里频率量级为 $2^i$。以上只要求排除比频率的对数乘二重对数更大的增长，无需任何正幂的角正则性。

还可以先将 (10) 的 $q_N$ 换成 $q_N-Q_0$，$Q_0$ 是任意固定常数，极限不变，因 $Jw=0$。把固定低频背景扣掉也不能改变发散，因为 (3) 可删去任意有限多个 $i$。

**剩下的问题。** (9) 分出了真实内部几何中一个紧角坐标，但导子所测的权是 $r^{-1\pm\gamma}$。差波使该权对普通范数可积，仍未保证转动导数有界。具体地，在 (10) 中 $J$ 虽只打在未取负幂的二阶矩逼近上，另一槽却需 $W_\chi(Q)$，还需同时处理角速度 $2^i$。已有超过半阶的 $Qw$ 自旋图没有直接给出所需的对数上盖。对给定 $r$ 的圆周周期性也不推出角分布均匀，第一谐波恒零仍允许原点有奇性。因此还未排除 (Z+)，也未处理非零双迹分支。

[pos]: ../../20261213-single-source-dynamics/work/position.md
[tr]: ../../20261213-single-source-dynamics/work/trace.md
