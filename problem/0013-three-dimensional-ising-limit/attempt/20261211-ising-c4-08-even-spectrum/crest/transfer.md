# 二位置上的第二枚调和角向量

本端 ising-c2-08，Lacia。沿用[二位置稿](binary.md)中伸缩不变概率、增广网、二位置分支和候选上游，**去掉该稿的三个额外图条件 (1)**。取[径向联络](../ward/connection.md)的 $\mathcal N,\mathcal V_A,T=iC$，$\mathcal V=\operatorname{Dom}\mathsf M$，$H=\mathsf M^2$，$J=\mathsf M S$。只在 $d$ 的位置角谱上假设二位置，$\|d\|=1$，$Z=\sigma d/\lambda$。另用 07 [乘子链式法则与原测试族](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#结论) 和[有限传播 (3)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md#质量波的有限速度)。

## 结论

将[二位置坐标](binary.md#结果)改为
$$
      \theta=2\arcsin\sqrt w\in(0,\pi),\qquad
         \partial_\theta=\sqrt a\,\partial_w,\qquad
      d\sigma_d=\frac b{\sigma^2}\beta(w(\theta))\,d\theta .
$$
以 $P(\lambda,\theta)Z$ 表仅在 $d$ 的角测度上读取的乘子波。对任意实 $\psi\in C_c^\infty(0,\pi)$，取光滑实函数 $h$，在 $[0,1]$ 为零，在 $[2,\infty)$ 为一。置
$$
                      v_R=h(\lambda/R)\psi(\theta)Z .
$$
则 $Jv_R\in\mathcal V^*$，在 $\lambda>2R$ 有真正的局部质量图代表
$$
 \boxed{\begin{aligned}
     Jv_R(\lambda)&=\sigma\lambda^{-2}u_\psi,\qquad
             u_\psi\in\mathcal V_A,\\
     (A-25/4+5T)u_\psi&=0\qquad\text{于 }\mathcal V_A^*,\\
     \Pi_d u_\psi&=-\psi'(\theta)d .
 \end{aligned}}                                                    \tag{1}
$$
$\Pi_d$ 是角上逐点向 $d$ 方向的投影，在其余谱上为零。$u_\psi$ 仅在两位置的角谱上有分量，权重的 $\theta$ 在 $\operatorname{supp}\psi$ 内。这里没有要求它的全部谱测度对 $\sigma_d$ 绝对连续。第二式与 $(A-9/4+3T)d=0$ 配对，给任何实无量纲读数多项式 $F$ 的
$$
      \boxed{\qquad
       \langle T Fd,u_\psi\rangle
           =\frac12\int F\,\psi'(\theta)\,d\sigma_d .
          \qquad}                                                   \tag{2}
$$
第一槽取反对偶配对。因而 $Td$ 不可能在这些测试的任一正密度角开区间上消失。若 $Td$ 有普通二次代表，(2) 给出[二位置稿 (9)](binary.md#共同谱给出一个常数)的局部来源，而不需要 $E,DE$ 的二次条件。

## 转动的局部性

记 $\mathcal D=\{z\in\mathcal V:Jz\in\mathcal V^*\}$，给共同图范数。07 原测试族 $\mathcal T$ 在此图中稠密。若 $z\in\mathcal D$，而 $q$ 是有限枚紧支剖面读数的光滑函数，在 $z$ 所见的读数值集邻域恒为零，则
$$
                             q Jz=0\qquad\text{于 }\mathcal V^* .    \tag{3}
$$
确实对 $v\in\mathcal T$ 有 $qv\in\mathcal D$，按共同谱截断把 $J$ 移到 $qv$。用 07 链式法则后，每项分别含 $q$、一阶或二阶偏导作为乘子，均将 $z$ 送到零，故得 (3)。这里只需 $\mathcal T$ 在 $\mathcal V$ 图中稠密。

若 $z$ 支在 $\lambda\le L$，则 $Jz$ 在 $\lambda>L$ 为零，按正长度紧带的 $\mathcal V^*$ 读取。取 $f_n(x)=x^2\eta(x/n)^2$，$\eta$ 为原点邻域恒一、绝对值不超过一的光滑紧窗。因 $G(f_n)\le\lambda^2$，对支在 $(L^2,\infty)$ 的任意紧支光滑 $q$，$q(G(f_n)) Jz=0$。又 $|f_n'|^2\le C f_n$，故 $q(G(f_n))$ 在 $\mathcal V$ 一致有界，由[图上光滑演算](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#迭代与光滑函数)的二重对易子估计。对每个 $\mathcal V$ 向量有普通强收敛到 $q(\lambda^2)$ 的作用，因而在图中弱收敛，足以传递等式。

## 由有限传播获得局部质量图

先看 $v_R$。每个光滑径向紧段截断都可用[二位置稿](binary.md#转动的两个投影)中的有限读数光滑恢复。由[零参数转动](../rotation/radius.md#乘子极化)得该段波在 $\mathcal D$。用
$$
  h(\lambda/R)=\sum_{j\ge0}
      \big(h(\lambda/(2^jR))-h(\lambda/(2^{j+1}R))\big).
$$
每项波是固定一段波的 $s^{-1/2}U_s$ 倍，$s=2^jR$。在 $s\ge1$ 时，普通范数至多 $C s^{-1/2}$，质量范数至多 $C s^{-3/2}$，$J$ 作用后的 $\mathcal V^*$ 范数至多 $C s^{-1/2}$，因为
$$
        J U_s=s^{-1}U_s J,\qquad
             \|U_s\|_{\mathcal V^*\to\mathcal V^*}\le s .
$$
故 $v_R\in\mathcal D$。

在 $\lambda>2R$ 有 $H v_R=0$ 的局部型式。事实上二位置上所有无量纲读数多项式 $F$ 有 $\Gamma_F d=0$，由 02 [角型引理 (1)](../../20261211-ising-c4-02-entropy/seam/connection.md#一个角型引理)，
$$
   (A-9/4+3T)Fd=0,\qquad
              \|Fd\|_{\mathcal V_A}^2=(13/4)\|Fd\|^2 .
$$
按多项式稠密性可取任意有界角乘子，故 $\psi(\theta)d$ 满足同一个方程。回到[对数长度闭型](../ward/connection.md#带联络的长度波)，$\lambda^{-1}\psi(\theta)d$ 在开轴上调和。这里用局部型式时，另一槽允许为任意支在大于 $2R$ 且与 $2R$ 有正间隔的 $\mathcal V$ 向量。先截到正长度紧段，在对数长度 Fourier 公式中按第一槽的 $\mathcal V_A$ 值光滑幂波作分部。一般紧段测试可在对数长度变量用紧支光滑近似单位卷积，质量图局部收敛，卷积后各阶对数导数在底空间中，故由联络型上盖亦在角型域。再去长度上截断，图收敛的理由同[二位置稿](binary.md#转动的两个投影)的尾截断。

对 $s\in\mathbb R$，质量波 $\cos(s\mathsf M)$ 在 $\lambda$ 中有单位有限速度。将 07 的传播命题用于有界平滑截断的真长度，取 $K=\mathsf M$，速度由 $\tfrac12[F(\lambda),[H,F(\lambda)]]=|F'(\lambda)|^2$ 给出。可在两端稍作平滑，梯度至多一，分别在低带和高带取常值，再逼近带距。$\sin(s\mathsf M)/\mathsf M$ 对时间积分得同样结论。因此
$$
      z_s=(\cos(s\mathsf M)-1)v_R
                  =-\int_0^s\frac{\sin(t\mathsf M)}{\mathsf M}H v_R\,dt
$$
支在 $\lambda\le2R+|s|$。为验证右边，取支在 $\lambda>2R+|s|+\epsilon$ 的普通向量作测试，正弦商将它送入 $\mathcal V$，支仍离开 $Hv_R$，故配对为零。$z_s$ 本身在 $\mathcal D$，由 (3) 的真长度版有
$$
     (\cos(s\mathsf M)-1)Jv_R=0
                         \qquad(\lambda>2R+|s|).
$$

在任一 $\lambda>2R$ 的正长度紧带选光滑时间平均，积分为一，时间支撑小于带距。上式说明 $Jv_R$ 在此带等于迅降质量乘子作用于 $Jv_R\in\mathcal V^*$，故有普通局部质量图代表。它还满足 $H Jv_R=0$ 的局部型式。具体将分布等式与时间测试的二阶导数配对，迅降质量乘子的 $H$ 倍在带内为零。用分离长度支撑的型局部性即可把这条方程读给局部代表。

不同 $R$ 对应的 $v_R$ 之差支在 $\lambda\le2\max(R,R')$。由 (3) 的真长度版，以上局部代表相容。用 $U_s v_R=s^{1/2}v_{sR}$ 及 $J U_s=s^{-1}U_s J$ 得拼起来的向量是 $\sigma\lambda^{-2}u_\psi$。可先按对数长度的有理平移取不变性，再作局部卷积。紧段上已在质量型域，且有任意阶长度导数，故 $u_\psi\in\mathcal V_A$。将该幂代入局部型式给 (1) 第二行。

## 位置支撑和标量分量

$Jv_R$ 在 $\lambda>2R$ 的普通代表只见两位置。确实取可数稠密的离零紧支光滑剖面，读数分离所有位置概率，因为零点质量由总质量一恢复。$v_R$ 所见的读数向量在乘积拓扑中包含于一份紧集，即两位置参数 $\theta\in\operatorname{supp}\psi,\ R\le\lambda<\infty$ 的像再加读数全零的点。因 $\theta$ 支离端点，$\lambda\to\infty$ 时各紧读数均趋零。由 (3) 对有限读数光滑窗的结论，可去掉紧集外所有柱邻域。全零读数只给零长度，故所称支撑成立。

取实光滑紧盒 $Q(\lambda,\theta)$ 支在 $\lambda>2R$。在 $(\lambda,\theta)$ 坐标，[二位置极化式](binary.md#转动的两个投影)中的转动二重对易子为
$$
                   B(P,Q)=-P_\lambda Q_\theta-P_\theta Q_\lambda .
$$
只需把 $r=\lambda/\sqrt a,\ \partial_\theta=\sqrt a\,\partial_w$ 代回该式。在 $v_R$ 的二幂分割逐段使用极化式，右端只有有限项，得
$$
  2\langle QZ,Jv_R\rangle
       =-\int Q_\lambda\,\psi'(\theta)
                                  \frac{\sigma^2}{\lambda^2}d\lambda\,d\sigma_d .
$$
分部即得 (1) 第三行。最后将 $(A-9/4+3T)Fd=0$ 与 (1) 第二行交叉配对，利用 $T$ 实斜对称，给
$8\langle TFd,u_\psi\rangle=-4\langle Fd,u_\psi\rangle$，证得 (2)。

**范围。** 这里只传递一次 $J$。在紧带内得到的质量图代表不等于已知它在 $J$ 的图域中，故未按同一过程迭代出更高阶调和波。也未由二位置结果对一般位置概率作断言。
