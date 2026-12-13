# 用高质量下的自旋读取任意分位窗

Lacia。逐条题定三维最近邻临界零场自由态磁切线。采用 02 [排除原子][atom]、[分位图 (1)、(4)][form]、07 [分位相位 (2)–(8)][phase]、[一次余项 (2)–(3)][carrier]及本端[有限轨道](../marginal/fiber.md)列出的候选前提。以下先用正质量翻号偶扇区。07 在有原子事件上读取原子的位置和质量。本页用该稿选取原子**以前**的计算，在无原子部分取连续秩，再用快速振荡的秩窗。得到的是整个位置乘法代数的读数，未得到移频前后质量图的误差速率。

## 结论

写 $M$ 为质量，$\mathcal J=MS$，自旋的符号取 07 [内部混合式 (1)][spin]。内部位置共同谱上记 $p$ 为概率，$q(t)$ 为分位函数，$\int_0^1 q=0,\ \|q\|_2=\Lambda$。取实 $\eta\in C_c^\infty(0,1)$ 且 $\int\eta=0$，令
$$
  K_\eta=\int_0^1 q(t)\eta(t)\,dt,\quad
  A_\eta(t)=\int_t^1 \eta(s)ds,\quad
  B_\eta(t)=-\eta(t)^2+2\eta'(t)A_\eta(t).
$$
$K_g$ 亦用于积分不为零的实 $g\in L^2(0,1)$。存在位置共同谱上的实有界乘子 $L_j$ 和频率 $v_j\to\infty$，使得 $L_j\to K_\eta$ 依谱测度收敛，且对于所有 $F\in C_b([0,\infty)\times\mathbb R)$ 有
$$
 \boxed{\quad
   e^{-iv_jL_j}
       F\!\left(M^2/v_j^2,\,2\mathcal J/v_j^2\right)e^{iv_jL_j}
          \ \longrightarrow\
                F\!\left(\|\eta\|_2^2,K_{B_\eta}\right)
                  \qquad\text{强算子拓扑}.
    \quad}                                                         \tag{1}
$$
依谱测度收敛指在任一向量的有限谱测度下依概率收敛。$L_j$ 可取为只用有限横区间的累积位置读数。这里没有用 $v_j(L_j-K_\eta)\to0$，也不据此将指数中的截断换成未截断分位窗。

特别，对**任意**非负 $g\in L^2(0,1)$，另有一列 $L_j,v_j$，其中 $L_j\to0$ 依谱测度收敛，使
$$
 \boxed{\quad
   e^{-iv_jL_j}
       F\!\left(M^2/v_j^2,\,2\mathcal J/v_j^2\right)e^{iv_jL_j}
          \ \longrightarrow\
                F\!\left(\int_0^1 g,\,K_g\right)
                \qquad\text{强算子拓扑}.
        \quad}                                                     \tag{2}
$$
取 $\int g=1$ 即可对 $2S/M$ 作任意有界连续测试。公式中的乘子依旧在指数内乘上大频率。给定有界有号窗，加常数可改成非负窗，不影响 $K_g$。

## 紧横截断和扇区

取 $\chi\in C_c^\infty((-2,2))$，在 $[-1,1]$ 为一，$0\le\chi\le1$。在外横质心 $Y$ 带和正紧 $b$ 带上写 $x$ 为内部位置，$\chi_D(t)=\chi(t/D)$，设
$$
  F_D(y)=\int_{Y+x\le y}\chi_D(Y+x)\,dp(x),\qquad
  P(t)=\int_0^t\eta(s)ds,\qquad
  L_D=-\int_{-2D}^{2D}P(F_D(y))\,dy .
$$
对固定 $D$，07 分位相位稿 (2)–(8) 在联合演算一节给出
$$
     e^{-ivL_D} F(M^2/v^2,2\mathcal J/v^2)e^{ivL_D}
                         \ \longrightarrow\ F(a_D,c_D),            \tag{3}
$$
其中令 $l_D(x)=-\chi_D(Y+x)\int_{Y+x}^{2D}\eta(F_D(y))dy$（支撑外置零），
$$
 \begin{aligned}
   d_D(x)&=\chi_D(Y+x)\eta(F_D(Y+x))
                 -\chi_D'(Y+x)\int_{Y+x}^{2D}\eta(F_D(y))dy,\\
   a_D&=\operatorname{Var}_p d_D,\qquad
   c_D=p(x d_D^2)-2\operatorname{Cov}_p(d_D,l_D).
 \end{aligned}                                                       \tag{4}
$$
这里用过无原子把原稿 (3) 的跳区平均换成一个值。原稿对 $L_D$ 的平滑宽度先取大常数除以 $v$，用其 (5) 外推消掉一阶误差，其 (6) 的对偶图余量最后由该常数趋于无穷去掉。整个联合演算在选原子之前已对任意光滑秩窗成立。保留 $Y$ 为外部变量，暂不指定 $Y=0$。

说明 (3) 的逐条使用。按[有限轨道](../marginal/fiber.md)先在 $X_\tau=\sigma_\tau X,\ 0<\tau<1$ 的直积分上用同一稠密测试和二阶式。07 一次余项稿的 (2) 在此直接沿用，所需的 $vT_{vv}$ 两半片真空积分只用质量累计的线性上盖，见本端[同一双代表计算 (2) 后](../marginal/piece.md)，对横窗用 $L^2$ 的一阶导数而保留 $v^{1/2}$。对剖面再作一次横导数也适用。其余量子化计算只用同一外带上的图公式。故 (3) 是在这整个直积分上的强极限。此时还不从强收敛直接取指定纤维。

## 符号化为一个线性读数

逐个谱点、$Y$ 固定。因为 $\eta,P$ 均在零与一的邻域为零，存在有限 $C$，使所有充分大 $D$ 时两者与 $F_D$ 的复合在 $[-C,C]$ 外恒为零。故 $L_D\to K_\eta$，由累积函数的分部或层饼公式，外位移乘 $\int\eta$ 为零。$d_D,l_D$ 一致有界，界可依赖该谱点，且
$$
     d_D(q(t))\to\eta(t),\qquad
     l_D(q(t))\to l(t)=-\int_{q(t)}^\infty\eta(F_p(x))\,dx .
$$
用 $F_p$ 表内位置的累积概率。首式用无原子给 $F_p(q(t))=t$ 几乎处处。由一次矩有限，(4) 逐点给出
$$
      a_\infty=\|\eta\|_2^2,\qquad
      c_\infty=\int q\,\eta^2-2\int l\,\eta .
$$
在 $(0,1)$ 内按 Stieltjes 微分有 $dl=\eta\,dq$。准确地说，任一内紧秩段的积分按累积值 $F_p(x)$ 推前 $dx$，所得为分位函数的分布导数，包括 $q$ 的跳跃；两端不在 $\eta$ 支撑内。这也可由写出每一子区间的原像长度得到。于是
$$
    \int l\eta=\int A_\eta\eta\,dq
              =\int q\left(\eta^2-A_\eta\eta'\right)dt,\qquad
    c_\infty=K_{B_\eta}.                                            \tag{5}
$$
特别 $\int B_\eta=\|\eta\|_2^2$，$\int\eta B_\eta=0$。后式由对 $\eta^2$ 分部得到。

## 去掉辅助单位和外坐标

先 $v\to\infty$ 再 $D\to\infty$，对有界连续 $F$ 用支配收敛。在直积分上选择一列 $D_j\to\infty,\ v_j'\to\infty$，使 (3) 左端强趋于 (5) 的演算。可只用 $C_0$ 的一份可数稠密表加恒等和可数稠密的向量，取子列使每份误差平方可和。由于这些算子按 $\tau,b,Y$ 分解，几乎每个三元组上均对整个内部空间有此强极限。目标是普通有限坐标上的联合谱演算，连续紧截断递增到一，故对所有有界连续 $F$ 亦成立。取一组合格的外参数。其 $\tau$ 纤维换回原 $X$ 时，$M,\mathcal J$ 各乘 $e^\tau$，$q$ 则乘 $e^{-\tau}$。因此置 $v_j=e^{-\tau}v_j'$，将该纤维的相位乘子乘 $e^\tau$ 作为 $L_j$，并将 (3) 的第二谱坐标再乘 $e^\tau$，即得 (1)。该过程允许事后指定原 $X$，并未选择零测的外位移。

## 快秩振荡

先令 $g=a^2$，$a\in C_c^\infty(0,1)$ 实。取
$$
     A_N(t)=-\frac{\sqrt2}{N}a(t)\sin Nt,\qquad
                  \eta_N=-A_N' .
$$
它们正好满足 (1) 的条件。$\eta_N\rightharpoonup0$，
$\|\eta_N\|_2^2\to\int g$，且
$$
        B_{\eta_N}=g(t)(1-3\cos(2Nt))+O_a(1/N).
$$
故对每份有限二阶矩的位置概率，$K_{\eta_N}\to0$，$K_{B_{\eta_N}}\to K_g$。先对固定 $N$ 作 (1)，再按 $N$ 取对角列。可用任一忠实有限谱测度的依概率收敛距离，同时安排 $L_j$ 的收敛。一般 $g\ge0$ 用 $a^2$ 在二次范数逼近，因 $|K_{g-a^2}|\le\Lambda\|g-a^2\|_2$，同一对角选择有效。得 (2)。

## 读数的范围

取 $g$ 为有理秩区间上的归一指标函数，这些 $K_g$ 在可数表上确定整个分位函数，因而确定整份位置概率。对任意有界有号窗，加常数后再除以积分，可由 (2) 只在 $M/v_j$ 的任意小固定一邻域读 $2S/M$。截外误差对每个固定输入趋零。特别对[传播 (1)](travel.md)的两个分离形状事件，可先逼近为有限多个分位窗的连续函数，继而用 (2) 的有限乘积读取传播两端，再按所测向量撤去逼近。每个因子允许自己的相位列。这里尚不能把 $M/v_j$ 的窗宽统一缩至 $1/v_j$，也未证[单纤维 (1)](slice.md)的磁径向性。

[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
[form]: ../../20261211-ising-c4-02-entropy/review/rank.md
[phase]: ../../20261211-ising-c4-07-radial-comparison/commutator/quantile.md
[carrier]: ../../20261211-ising-c4-07-radial-comparison/commutator/carrier.md
[spin]: ../../20261211-ising-c4-07-radial-comparison/commutator/internal.md
