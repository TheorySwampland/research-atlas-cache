# 两个方向差覆盖全部剪切软波

ising-03，Lacia。2026-12-12 UTC，条件证明。用 08 [整个横窗球 (1)、(3)–(5)](../../20261211-ising-c4-08-even-spectrum/pencil/uniform.md)、[五分之六法向壳 (2)–(3)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)、[横频差 (3)–(4)](../../20261211-ising-c4-08-even-spectrum/pencil/vanish.md)、02 [有限窗换元 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md)及其全部候选输入。前三稿的本机 Git blob 前缀为 99c719c7、b18ef61c、3124fb6e。本文只在 08 位置纯奇异与横窗球消项均成立的测试扇区使用。包括相应的翻号偶测试，未把这一前提移到别的扇区。

## 单位和结论

取任意实际磁切线 $X$，$X_t=\sigma_t X$，$0\le t\le1$，始终保留标签 $t$ 和 $dt$。$P>1$，
\[
    Y_{P,t}=\sigma_{-\log P}X_t,\qquad
    (u',v',y')=(P^3 u,v/P,Py).
\]
这是伸缩换元与推进的复合，保持原点两楔。令 $U_{P,t}$ 为从 $Y_{P,t}$ 的空间到 $X_t$ 的酉。用 $2du\,dv-dy^2$，时空动量相位为 $au+bv-ky$，质量为 $M$，则新变量是
\[
      \alpha=a/P^3,\qquad \beta=P b,\qquad m=M/P,\qquad \lambda=k/P .
\]
在固定 $a$ 的适配轴中，记 $\ell,\tau,\omega$ 为[静止系三个标签](../../20261211-ising-c4-08-even-spectrum/average.md#固定质量上的两个正交分量)，$\ell=-M^{-2}\Theta$，$\tau,\omega$ 为无迹对角、非对角。取
\[
   F=(F_1,F_2)\in L^2\!\left(
             \mathbb R_+\times\mathbb R_+\times\mathbb R,
                    d\alpha\,dm\,d\lambda/\alpha\right)^2 .
\]
以 $w_Z(F)$ 表在切线 $Z$ 中由这两列剪切真空波按 $F$ 作系数得到的向量，只在下述有限窗二次空间中对一般 $F$ 取值。取 08 的[原点推进 Gaussian 测试](../../20261211-ising-c4-08-even-spectrum/normal/local.md#结论) $x$ 的有限复张成，$x_t=A_t\Omega_t=A'_t\Omega_t$，$A_t,A'_t$ 分别属于右、左楔，取该稿的有界代表。记 $R_x=A'-A$，反侧起步时整体符号无关。则
\[
   \boxed{\quad
         \lim_{P\to\infty}\int_0^1
              \|R_{x,t} U_{P,t}\,w_{Y_{P,t}}(F)\|^2\,dt=0 .
        \quad}                                                      \tag{1}
\]
允许 $F$ 乘任意一致有界的标量标签权。这里法向能量尺度是 $P^3$，质量尺度为 $P$。谱系数 $F$ 固定，不要求其横动量窄于质量。

在旧单位中向量系数为
\[
      P^{-1}F(a/P^3,M/P,k/P).
\]
确实 $dM$ 所在位置用真实的 $d\rho_{2,X_t}(M)$，其按换元多出一个 $P$，$dk$ 也多一个 $P$。适配静止轴随伸缩与推进共同搬运。按 02 稿 (3)，长度一的中心窗上有
\[
     \int_0^1\|w_{Y_{P,t}}(F)\|^2dt
                 \le C\|F\|^2                                             \tag{2}
\]
常数独立于 $P$。此处没有对单纤维的质量密度作假设。

## 去掉原点频率限制

固定 $\widehat h\in C_c^\infty(\mathbb R)$，取 $h$ 为其 Fourier 原像。令 $\gamma$ 光滑紧支，在零附近恒一，
\[
            h_P(y)=\sqrt P\,\gamma(y)h(Py).
\]
它满足横窗球稿 (3)，频带可取任何包含 $\operatorname{supp}\widehat h$ 于内部的固定紧区间 $J$。从 $h_P$ 去掉 $\gamma$ 的误差在任意固定 Sobolev 范数中按 $P$ 的任意逆幂趋零。

对任意固定实 $q$ 使 $-q\notin J$，取支在避开 $-q$ 的紧集、在 $J$ 邻域为一的光滑函数 $\zeta$。取 $\gamma_1$ 在 $\operatorname{supp}\gamma$ 的正邻域为一，支撑紧。设
\[
   f_{P,q}=P^{-2}e^{iqPy}\gamma_1
         \left(\frac{-\zeta(\xi)}{(\xi+q)^2}\right)(D_y/P)h_P,
              \qquad D_y=-i\partial_y .
\]
则 $f_{P,q}''=e^{iqPy}h_P+O_{L^2,N}(P^{-N})$，任意固定阶导数至多按 $P$ 多项式增长。由横窗球稿 (1)，对任意固定法向正紧带的乘子 $\varphi$，
\[
               P^{5/2}\varphi(a/P^3)H_{f_{P,q}}x\longrightarrow0 .
\]
这里仅对原稿那一类光滑 $\varphi=\chi\,\widehat{\rho''}$ 使用下一步。按横窗球稿 (5)，移回横频得
\[
                         R_x v_{P,q}(h_P)\longrightarrow0 .          \tag{3}
\]
原稿为得到相对于 $q$ 的一致界，对 $J$ 与 $q$ 的距离另有要求。此处 $q$ 固定，(5) 的证明只用刚给的二阶导数逼近、共同紧支与多项式半范数。具体地用法向壳稿 (2) 作用于 $f_{P,q}$，乘 $P^{1/4}$ 的余项为 $O(P^{-1/2})$，随后在真空波与代表之间换过 $e^{-iqPZ}$，费用按横频差稿 (3) 的计算为 $o(1)$。$Z=N/a$ 表反向零旋转生成元除以 $a$。这一论证同样允许 $q=0$ 而 $J$ 避开零。

## 读出两枚偏振

在横频差稿 (4) 与横窗球稿 (4) 的计算中，取 $q,r$ 固定且 $-q,-r$ 均不在 $J$。在旧单位中，$v_{P,q}(h_P)-v_{P,r}(h_P)$ 等于下列波加上范数趋零的误差
\[
    P^{-1}\widehat h(\lambda)\,
          c_\theta\chi(\alpha)\alpha\widehat\rho(\alpha)
           \big[Q(m,\lambda+q)-Q(m,\lambda+r)\big] ,
\]
\[
    Q(m,s)=\tfrac12\ell+
              \frac{s^2-m^2}{m^2+s^2}\tau
                  -\frac{2ms}{m^2+s^2}\omega .                       \tag{4}
\]
此处 $\rho$ 是法向测试原函数，$c_\theta\ne0$ 是纵向阶跃的常数。适配轴翻转时 $\omega$ 项整体换号。公式由 $T_{yy}$ 的三项 $M^2(\ell/2-\tau),-2Mk\,\omega,k^2(\ell/2+\tau)$ 得到。真空波的纵向因子在 $m$ 的正紧带及 $\lambda\in J$ 上一致趋向该常数，在整个半轴上差波的系数按 $C\min(1,|q-r|/m)$ 支配。积分取序见横窗球稿 (4)，$h_P$ 的 Fourier 系数换成 $P^{-1/2}\widehat h(k/P)$ 由前节的误差给出。

因此 (3) 消去 (4) 中全部差波，$\ell$ 项恰好抵消。通过选择 $\chi$，$\chi(\alpha)\alpha\widehat\rho(\alpha)$ 可给出任意正半轴紧支光滑测试。确实每个正紧带都可以先取足够窄的法向原函数使其 Fourier 变换在该带非零，再作有限个光滑分片。若要求 $\chi$ 在某段恒一，可用两个此种截断的差，在待测带外另取共同的恒一段。法向壳公式只用固定光滑正紧带的截断，零端不参与。

## 二次稠密性

只需对可数有理的 $q,r$ 和有理端点 $J$ 验证正交补为零。设一对 $L^2$ 函数与上述全部差波正交。以 $\alpha,\lambda$ 两个变量的任意张量测试分离，对几乎所有固定 $\alpha,\lambda$，两函数在 $m$ 上二次可积，并与所有 $s=\lambda+q,\ t=\lambda+r$ 的 $Q(m,s)-Q(m,t)$ 正交，$s,t\ne0$。这些差在 $L^2(dm)$ 关于 $s,t$ 连续，包括趋向零时，因其范数至多为 $C\sqrt{|s-t|}$。故可对全部实 $s,t$ 使用。将 $s,-s,0$ 的取值线性组合，得到两列分别与
\[
         \frac{s^2}{m^2+s^2},\qquad \frac{ms}{m^2+s^2}
                              \qquad(s>0)                              \tag{5}
\]
正交。

若 $u(m)$ 是相应列，$a(m)$ 分别为 $1,m$，则
$d\nu=a(m)u(m)(1+m^2)^{-1}dm$ 是有限复测度。由 (5)，对所有 $s>0$ 有
$\int (1+m^2)(m^2+s^2)^{-1}\,d\nu=0$。先取 $s=1$，再得全部 $(m^2+s^2)^{-1}$ 积分为零。按 $s^2$ 在一处求任意阶导数，得 $(1+m^2)^{-1}$ 的全部多项式积分为零。紧区间多项式逼近给 $\nu=0$。故两函数都为零。结合 (2) 及 $R_x$ 有界即证 (1)。

单凭 (4) 的差不能测 $\ell$ 列。这是精确的代数消项。若要得到同一尺度的迹波，还须有从这些线性剪切波向非线性代数传递的步骤。
