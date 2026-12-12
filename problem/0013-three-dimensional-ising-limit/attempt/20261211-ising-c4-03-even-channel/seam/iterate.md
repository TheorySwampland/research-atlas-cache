# 在后半热段重用格质量，任意对数幂

ising-03，Lacia。2026-12-12 UTC，条件证明。使用[反复估计 (1)–(4)](loop.md)、[横格 (1)–(5)](cell.md)、[两种取样的变中心论证](typical.md#移动中心和倍率)及全部候选前提。仍取原点推进 Gaussian 测试的固定有限张成，只用上述计算成立的扇区。本页去掉前稿的对数幂上限，关键是用已经得到的格上小量控制下一轮热方程的边值。

## 结论

对任意固定 $d>0$、固定紧区间 $K$，
\[
 \boxed{\quad
    \sup_{c\in\mathbb R}
    \sup_{\substack{f\in C_c^\infty(c+K)\\\|f''\|_2\le1}}
        A^{5/6}\|\mathbf1_{\{A\le a\le2A\}}H_f x\|
                   \le C_{d,x,K}(\log A)^{-d}\qquad(A\ge2).
      \quad}                                                       \tag{1}
\]
每份 $x$ 在固定实际切线的单位中心窗上使用。允许整个横窗随标签作任意可测的有界平移，常数与位移上界无关，仍要求形状固定。特别对每个固定 $d>0$，
\[
          \|(1+a)^{5/6}(\log(2+a))^d H_f x\|
                          \le C_{x,K,d}\|f''\|_2                   \tag{2}
\]
同样允许横移。小 $a$ 只用 $b x$，大 $a$ 端由 (1) 的 $d+1$ 版本按壳求平方和。

在每枚指定的实际切线 $X$ 上，内部位置概率 $p$ 的交换谱几乎处处，任意 $d>0$ 都有
\[
 \boxed{\begin{aligned}
    \frac{p([y-r,y+r])}{r(\log(1/r))^d}
                            &\longrightarrow\infty
                                     &&(p\text{ 几乎每个 }y),\\
    \frac{p([y-r,y+r])}{r}(\log(1/r))^d
                            &\longrightarrow0
                                     &&(dy\text{ 几乎每个 }y).
 \end{aligned}}                                                     \tag{3}
\]
因此[薄剖面](barrier.md)和[两档联合分布](joint.md)的倍率条件可改为
$\liminf_j P_j B_j(\log P_j)^d>0$ 对某个固定有限的 $d>0$ 成立，保留各自其余条件及源向量的扇区限制。在 (1)–(3) 中未取得 $A$ 或 $r$ 的固定额外正幂。

## 两个密度幂分处三分之二两侧

采用低密度格稿的 $F_s(L)$，即 $r=e^{-s}$ 的网格，以固定形状 Cauchy 权 $\omega$ 加权的 $\min(\mathsf L(I),Lr)$ 求和，再按 $x$ 谱积分。网格原点及权中心允许共同平移。设
\[
            0<\beta<2/3<\alpha<1,\qquad
            u(L)=\min(L^\alpha,L^\beta) .
\]
用 $\mathcal F(\lambda,\alpha,\beta)$ 表对每个固定 $n>0$ 有
\[
      F_s(L)\le C_{x,n}\,T^{-\lambda}u(L)
                          \qquad(s\ge T\ge2,\ L\ge T^{-n}).         \tag{4}
\]
量词遍及上述测试族和标签平移，$\lambda>0$。前稿已经有 $\mathcal F(\lambda,4/5,2/5)$，$0<\lambda<1$。

第一步，(4) 推出 (1) 对任意 $d<\lambda/2$ 成立，无需 $\lambda\le1$。确实按[前稿从格到壳](loop.md#从格到下一枚壳)，$T=\log(1/s)$，在 $T^{-n}\le st\le T^n$，
\[
      d_x(t,s)\le C T^{-\lambda}
                    \min\{(st)^{1-\alpha},(st)^{1-\beta}\}.
\]
在[横格稿](cell.md)把 $T^{\pm8}$ 换成 $T^{\pm M}$，固定 $M>4d+8$。大端 $O(T^{-M/4})$，小端仍用该稿的 $l^{-1/32}$ 和 $d_x(t,s)\le C_x st$，取足够大的固定阶。远中心的 $H^2(1+L)=o(P^{4/3})$ 对每个固定 $M$ 不变。中间段取 $R=T^\eta$。在 (5) 的第三项代入上式，$l\le1$ 付
$C T^{-\lambda/2}R^{2-\beta}l^{(2-3\beta)/4}$，
$l\ge1$ 付
$C T^{-\lambda/2}R^{2-\alpha}l^{(2-3\alpha)/4}$。
两者均向各自尾端可积。选 $\eta>0$ 充分小，再将该稿中的截断逆幂次数 $j$ 提到 $j\eta>d+M/4+1$，得到 (1)。常数可以依赖这两个密度幂与 $2/3$ 的距离。变中心按[两种取样稿](typical.md#移动中心和倍率)逐行实施。

## 热原函数的边值也可使用 (4)

第二步，取 $0\le d<\lambda/2$，设 (1) 及 (4) 已成立。定义
\[
   \lambda'=\frac{6d+2+2\lambda}{5},\quad
   \alpha'=\frac{2(1+\alpha)}5,\quad
   \beta'=\frac{2(1+\beta)}5,\qquad
   u'(L)=(Lu(L))^{2/5}.
\]
这里 $u'$ 记下一轮的函数。仍有 $\beta'<2/3<\alpha'$。将证明 $\mathcal F(\lambda',\alpha',\beta')$。

先沿用[低密度格 (4)](dilute.md#热层和总动量)的 $\Psi_L$，取 $\Psi_L(0)=0$ 和 $\Psi_L'(3L)=0$。在 $m\ge0$ 逐点有
\[
                   |\Psi_L(m)|\le C L\min(m,L).
\]
对任意 $s$，$m=(h_0)_r*\mathsf L$，$r=e^{-s}$。记 $p_i=\mathsf L([ir,(i+1)r))$，则在第 $i$ 格有
\[
                   m(y)\le C\sum_j e^{-c j^2}p_{i+j}/r .            \tag{5}
\]
这里截断值进入卷积时必须同时放大。由 $\min(\sum a_j,L)\le\sum\min(a_j,L)$ 与权的相邻比，
\[
 \mathbb E_x\int\omega(y)\min(m(y),L)\,dy
      \le C\sum_j(1+j^2)e^{-c j^2}
                                   F_s(e^{c j^2} L).               \tag{6}
\]
因 $\alpha<1$，(4) 给右侧上盖 $C T^{-\lambda}u(L)$。在 $T/2\le s\le T$ 应把 (4) 中 $T$ 取为 $T/2$，阈值 $L\ge T^{-n}$ 可用稍大的固定幂保证。于是两端的热原函数积分和含 $\omega''$ 的误差项均可用这一上盖，后一项用 $|\omega''|\le C\omega$。得
\[
        \boxed{\qquad
            \overline Y_T(L)\le C T^{-1-\lambda} L u(L)
                                     \qquad(L\ge T^{-n}).
              \qquad}                                              \tag{7}
\]
横线仍取 $[T/2,T]$ 的归一平均。整个步骤中只用上轮已知的 $\mathcal F$，未先使用下一轮的格上结论。

## 改进后的格量

置 $W_T(L)=T^{-\lambda'}u'(L)$。在[前稿 (4)](loop.md#一次改进)的估计中取
\[
             R=\left(\frac{T^{1+\lambda-2d}}{Lu(L)}\right)^{3/10}.
\]
只需 $T^{-n}\le L\le T^J$，固定 $J$ 取得 $J\beta'>\lambda'$。因此 $R$ 在两个固定 $T$ 幂之间，高低壳的门槛 $R e^{3s/2}$ 的对数仍与 $T$ 同阶，前稿所列幂范围可直接按这两个幂放大。逐项有
\[
           T^{-d}R^{1/3}\sqrt{T^{-1-\lambda}Lu(L)}=W_T(L),\qquad
           T^{-d}R^{-2/3}=\sqrt{W_T(L)} .
\]
又因为 $u(L)\le L^{2/3}$ 及 $\lambda'\le1+\lambda$，
\[
              \overline Y_T(L)/L\le C T^{-1-\lambda}u(L)
                              \le C W_T(L).
\]
故实极化中的交叉误差
$\sqrt{\overline X_T(2L)\overline Y_T(L)/L}$
仍能由同一上确界的平方根支付。取
$D_T=\sup_{L\ge T^{-n}}\overline X_T(L)/W_T(L)$，
$L>T^J$ 已由 $\int W=C b$ 统一控制。由前稿 (4) 得 $D_T\le C(1+\sqrt{D_T+1})$，所以
$\overline X_T(L)\le C W_T(L)$。按[格质量比较 (8)](dilute.md#换成实际区间)重做吸收即可得 (4) 的下一轮。这里需要 $\alpha'<1$，过重邻格一项的系数为阈值放大倍率的 $\alpha'-1$ 次幂。按标签搬原点仍只在位置积分上作一次共同平移。

## 迭代与取样

初取 $\lambda=1/2,\ \alpha=4/5,\ \beta=2/5$。每一步取 $d=\lambda/2-1/12$，则
$\lambda'=\lambda+3/10$。两枚密度幂到 $2/3$ 的距离各乘 $2/5$，每个有限步骤仍严格分处两侧。故 (4) 的 $\lambda$ 可以任意大，(1) 也可用任意固定 $d$。这给 (2)。

对于 (3) 及移动中心，按[两种取样稿](typical.md)，分别用 $L=T^l$ 与 $L=T^{-l}$，$l$ 取任意固定正数。阈值外的自身采样质量和 Lebesgue 测度上盖分别为
\[
               C T^{-\lambda+l\beta},
                \qquad C T^{-\lambda+l(1-\alpha)} .
\]
先取 $\lambda>l+1$ 的一轮，再取 $T=2^k$ 即可和。任意欲证的 $d$ 取 $l>d$，用可数个 $l$ 即给 (3)。同稿中移楔所用的强相位估计用 (4) 及每轮的变中心版本，取 $\lambda>d+1$，故改进的倍率成立。特别对于 Lebesgue 几乎每个 $y$ 和任意有限 $d$，有
$\int_{|z-y|<1/2}|z-y|^{-1}(\log(1/|z-y|))^d\,dp(z)<\infty$。

本页仅有有限轮的幂，未对轮数增长时的常数给上盖。该估计没有消去所有临界切线上的应力迹。
