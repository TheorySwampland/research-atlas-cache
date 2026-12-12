# 单侧频率与局域态的二次型距离

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。取任一实际磁切线，使用 [08 局域应力](../operator.md)、[03 局部涂抹的从属性](../../20261211-ising-c4-03-even-channel/seam/pair.md#不微分横向振幅的图界) 及其上游。度规 $2du\,dv-dy^2$，动量 $a,b,-k$ 匹配三个坐标，$a,b\ge0,\ k^2\le2ab$，$D=(a+b)/\sqrt2$，只在真空有零时间能量。以下常数可在实际切线间统一。

## 非自伴局域词的低法向能量

令 $q\ge1$，局域盒包含于
$$
          |u|\le C_0q,\qquad |v|\le C_0,\qquad |y|\le C_0\sqrt q .
$$
$Z$ 是该盒内的局域有界算子、紧支应力涂抹或它们的有限乘积和。要求所有因子及形式伴随保持平移光滑域，支撑严格类空的词在该域交换，且两份真空向量都有一阶时间图。对有界局域因子可用局域小平移磨光取得这些条件。在交换子中允许直接用形式伴随 $Z^\dagger$。记
$$
   z=(Z-\langle\Omega,Z\Omega\rangle)\Omega,\qquad
   z^\sharp=(Z^\dagger-\langle\Omega,Z^\dagger\Omega\rangle)\Omega .
$$
设 $R\ge 3,\ q\le R,\ R^{-M}\le u_0\le R^M$，$M\ge1$ 固定，
$$
        \|z\|\le u_0,\qquad
           \|(1+D)z\|+\|(1+D)z^\sharp\|\le R^M .
$$
对任何固定 $N>0$、$H\ge1$、$\epsilon>0$，
$$
 \boxed{\quad
    \|\mathbf1_{\{a\le\epsilon\}}z\|
       \le C_{M,N} (1+\log R)^3
                      (q\epsilon H)^{1/4} u_0
            + \|\mathbf1_{\{b>H\}}z\|+C_{M,N}R^{-N}.
       \quad}                                                        \tag{1}
$$
主要系数只用 $\|z\|$ 的上盖。对 $z^\sharp$ 允许用大的固定幂。为此先在 $u=0$ 处的交换子中取正 $b$ 带。

先排除 $b$ 的极小端。如 [08 粗格稿 (2)](../pencil/mean.md#局域-hermitian-词的低动量)，写 $\mu$ 为 $z$ 的能动量谱积分，$\mu^\sharp$ 对应 $z^\sharp$，$\mathbf p$ 为普通两维空间动量。真空交换子在普通时间零处的一阶导数给出
$$
         \int D e^{-i\mathbf x\cdot\mathbf p}\,d\mu+
         \int D e^{i\mathbf x\cdot\mathbf p}\,d\mu^\sharp=0
                                      \qquad(|\mathbf x|>Cq) .
$$
因此 $D\,d\mu$ 在 $\mathbf p$ 上的推前有密度上盖 $C R^{2M+2}$。确实左边有共同点上盖 $C R^{2M}$，支撑面积 $O(q^2)$，反变换后两份测度均非负。对 $0<\xi<1$，在 $D\le\xi^{1/8}$ 上分二倍壳，用 $|\mathbf p|\le D$，在 $D>\xi^{-1/8}$ 上用图。中段若 $b<\xi$，则 $|k|\le C \xi^{7/16}$，另一空间动量至多 $\xi^{-1/8}$，故
$$
         \mu(b<\xi)\le C R^{2M+2} \xi^{1/8}.
$$
可先选 $M_1$ 使 $b<R^{-M_1}$ 与 $b>R^{M_1}$ 的范数均至多 $C R^{-N}$。

取实非负 Gevrey 二阶窗 $\chi$，支在 $(1/2,3)$，在 $[1,2]$ 上为一。对任意 $B>0$ 记
$$
          F_B(y)=\int e^{-iyk}\chi(b/B)\,d\mu .
$$
设 $\widehat\theta=\chi$，用正相位 Fourier。先写
$$
 F_B(y)=\int_{\mathbb R} B\theta(Bt)
       \left(\int e^{itb-iyk}d\mu
                      -\int e^{-itb+iyk}d\mu^\sharp\right)dt .       \tag{2}
$$
第二项为零，因为 $b\ge0$。圆括号是法向位移零的真空交换子，在
$|y|>C\sqrt{q(1+|t|)}$ 上为零。因 $|\theta(t)|\le C e^{-c\sqrt{|t|}}$，得到
$$
 |F_B(y)|\le C u_0^2,\qquad
 |F_B(y)|\le C R^{2M}\exp(-c|y|\sqrt{B/q})
                                        \quad(|y|>C\sqrt q).
$$
分别在 $|y|\le C_{M}\sqrt q(1+B^{-1/2}\log R)$ 的内外使用，得
$$
             \|F_B\|_1\le C_M u_0^2\sqrt q(1+B^{-1/2}\log R).
$$
于是 $B\le b\le2B$ 时的 $k$ 密度由右边的固定倍控制。在 $a\le\epsilon$ 时只需积 $|k|\le2\sqrt{\epsilon B}$，本带质量至多
$$
                  C_M u_0^2\sqrt{q\epsilon}\,(\sqrt B+\log R).
$$
在 $R^{-M_1}\le b\le\min(H,R^{M_1})$ 求至多 $C_{M,N}(1+\log R)$ 带的和，开方给出 (1)。核心是小 $B$ 处的横距 $B^{-1/2}$ 恰被横动量区间抵消。

## 与远处自伴元的配对

仍取上述条件。令 $P=P^*$ 有界，假设对 $|s|<R/4$，$P$ 与法向平移 $s$ 后的 $Z$ 及形式伴随交换，至少真空的两份配对可交换。则
$$
 \boxed{\quad
 |\langle z,P\Omega\rangle|
    \le C_{M,N}\|P\Omega\|\left[
         (1+\log R)^5(qH/R)^{1/4}u_0
              +\|\mathbf1_{\{b>H\}}z\|+R^{-N}\right].
      \quad}                                                         \tag{3}
$$
为证此式，取 $h$ 为实 Gevrey 二阶函数，在 $(-\infty,1/2]$ 为零，在 $[1,\infty)$ 为一。将 $h(a/\epsilon)$ 作用于 $z$，其中 $\epsilon=C_{M,N}(1+\log R)^2/R$。两函数
$$
       \langle P\Omega,e^{isa} z\rangle,\qquad
       \langle e^{isa} z^\sharp,P\Omega\rangle
$$
在 $|s|<R/4$ 相等。把它们与 $h(\,\cdot\,/\epsilon)$ 的逆核配对，只保留第一份正频率。逆核在 $s\ne0$ 的模至多 $C|s|^{-1}e^{-c\sqrt{\epsilon|s|}}$，由 $h'$ 的 Fourier 衰减可见。两式在内区相消，故高带至多 $C R^M e^{-c'\sqrt{\epsilon R}}\|P\Omega\|$。可先把逆核乘趋一的 Gaussian，等于在频率上用近似单位磨光，再按谱支配和外区绝对积分取极限。余项用 (1)。本式不以大盒外算子的算子范数计费。

## 以局域有界列逼近一枚向量

下面是独立的 Hilbert 空间论证。令 $\mathcal N$ 为 von Neumann 代数，$\Omega$ 为单位向量，不要求循环或分离。取有限列向量 $\eta\in\mathcal H^{\oplus l}$，$\|\eta\|=e>0$。$P\in\mathcal N'$ 在每槽相同作用。设对全体有界自伴 $P\in\mathcal N'$，
$$
          |\langle\eta,P\eta\rangle-e^2\langle\Omega,P\Omega\rangle|
                                   \le \rho\|P\Omega\| .            \tag{4}
$$
则存在列算子 $C=(C_1,\ldots,C_l)^\top$，$C_i\in\mathcal N$，使
$$
 \boxed{\quad
 \|C\|\le e,\qquad
 \Re\langle\eta,C\Omega\rangle\ge e^2-\rho^2/(2e^2),\qquad
 \|\eta-C\Omega\|\le\rho/e,\qquad
 \|(C^*C-e^2)\Omega\|\le \rho .
       \quad}                                                        \tag{5}
$$
列范数指从 $\mathcal H$ 到直和的算子范数。证明给出所需的局域版保真度公式，避免额外要求代数为某一型或存在特定等距元。

先令 $x=\eta/e$，$\delta=\rho/e^2$。对 $\|C_0\|\le1$ 的局域列，可能的 $y=C_0\Omega$ 恰是满足下列条件的向量
$$
    \langle y,D_1 y\rangle\le\langle\Omega,D_1\Omega\rangle
                          \qquad(0\le D_1\in\mathcal N').
$$
反向由 $P\Omega\mapsto Py$ 在 $\mathcal N'\Omega$ 上为压缩，延到闭包后在正交补取零。它与 $\mathcal N'$ 交织，故每槽都在 $\mathcal N$。这个可行集弱紧，且有
$$
   \max_y \Re\langle x,y\rangle
       =\inf_{\substack{D_1\in\mathcal N'\\D_1>0,\ D_1^{-1}\ {\rm 有界}}}
            \tfrac12\left(\langle x,D_1^{-1}x\rangle
                          +\langle\Omega,D_1\Omega\rangle\right).    \tag{6}
$$
一边由配方。另一边先取有限枚非零约束 $D_i$，含单位，略调为
$\langle y,D_i y\rangle\le\omega(D_i)+\zeta$，$\zeta>0$，其中 $\omega(D)=\langle\Omega,D\Omega\rangle$。零向量严格可行。对高于此有限问题上确界的 $a_0$，点 $(0,\dots,0,a_0)$ 不在下述开凸集内
$$
 \left\{(s_1,\ldots,s_l,t):
  \exists y,\ s_i>\langle y,D_i y\rangle-\omega(D_i)-\zeta,\
                          t<\Re\langle x,y\rangle\right\}.
$$
这里 $l$ 暂指约束数。用有限维分离，末坐标乘子因严格可行可规范为一，其余乘子为非负的 $\lambda_i/2$ 并在上界中减去。于是
$$
       \sup_y\{\Re\langle x,y\rangle-
                 \tfrac12\langle y,(\textstyle\sum_i\lambda_iD_i)y\rangle\}
                 +\tfrac12\textstyle\sum_i\lambda_i(\omega(D_i)+\zeta)
                         \le a_0 .
$$
给和算子再加 $\delta_1 I$ 后左边的上确界只减小。按正可逆算子配方，得到 (6) 右边至多 $a_0+\delta_1/2$。让 $\delta_1,\zeta\downarrow0$ 并增加有限约束，含单位约束给定共同弱紧球，故极限为全体约束的最大值。证得 (6)。

对 (6) 中的 $D_1$ 取谱测度。$x$ 的测度相对 $\Omega$ 的概率测度 $\mu$ 有密度 $f$，$f\ge0,\ \int f=1,\ \int(f-1)^2\,d\mu\le\delta^2$。这是对 $D_1$ 的任意有界实函数应用 (4) 的二次对偶。故 (6) 中每项至少为
$$
        \int\sqrt f\,d\mu
              =1-\tfrac12\int(\sqrt f-1)^2d\mu\ge1-\delta^2/2.
$$
取最大向量的列再乘 $e$。内积下盖和列范数立刻给 (5) 中的逼近误差。又
$0\le e^2-C^*C\le e^2 I$，且 $e^2-\|C\Omega\|^2\le\rho^2/e^2$，后者由内积下盖和 $2\Re\langle\eta,C\Omega\rangle\le e^2+\|C\Omega\|^2$。故算子差在真空上的平方范数至多 $\rho^2$。
