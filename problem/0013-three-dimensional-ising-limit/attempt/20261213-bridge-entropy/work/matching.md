# 同一质量上的无穷秩与换轴前后的真长度

## 1　结论

在[两偏振稿](polarization.md)的最后一例中，改变动量时，输出质量 $m$ 上的向量由三条固定方向承载。能否保留这样的有限维结构，只把这几个方向分配到任意多的静止自旋上？

以下给出否定结论，并给出更强的量化障碍。取题定 Ising 反例归约的伸缩不变测度 $\pi_*$，只要求
$$
      0<\int b\,d\pi_*<\infty,\qquad \int\sqrt b\,d\pi_*<\infty
$$
以及 02 [全轨道自旋 (1)–(6)][spin] 的前件。允许总质量无穷。按该稿的候选归约，若 C 失败，存在这样一份测度且下述 $B>0$。本文保留上游候选条件。没有使用零双迹。

用[特征线稿](characteristic.md)的 $U_p=\mathscr R(p)N_p$。$M>0$ 为内部质量，$S$ 为整数静止自旋。按 02 [换轴导数 (1)–(2)][speed]，在直积分的伸缩标架内
$$
        U_p(m)=u(m/p),\quad u(m)=U_1(m),\quad
        \int_0^\infty(1+m^2)\|u(m)\|^2dm=2B .
$$
这是正质量 $dm$ 与同一个重数空间 $\mathcal N$ 的表示。标架可逐个自旋选择，故 $S$ 在 $\mathcal N$ 上不依赖 $m$，因为伸缩不改变静止自旋。令 $C_R$ 是 $\mathcal N$ 中 $\{S>R\}$ 或 $\{S<-R\}$ 的投影，两次分别成立。则
$$
 \boxed{\begin{aligned}
   R\int_I (1+m^2)\|C_Ru(m)\|^2dm&\longrightarrow0
                          &&(I\Subset(0,\infty)),\\
   R\int_A^\infty (1+m^2)\|C_Ru(m)\|^2dm&\longrightarrow\infty
                          &&(0<A<\infty).
 \end{aligned}}                                                    \tag{1}
$$
同一个自旋截尾在固定质量带及全高质量段上给出相反极限。特别地，对几乎每个固定输出质量，任一正动量开段中这些波的本质闭线性张成，在任何一侧静止自旋半轴删去有限首段后仍是**无穷维**。结论针对反例测度的直积分，未推断逐条切线的重数。它禁止在同一质量上用有限个形状拟合全部波，即使允许每个形状本身的自旋支撑无界。

另有逐条切线的几何检验。设
$$
  L_v=-2MS/(M^2+v^2),\quad
  D_v=(1+M^2/v^2)^{1/2},\quad
  Y_v=v^2\Lambda^2 Z_v/2,\quad
  d\zeta_X(x)=\langle Z,\mu(dx)Z\rangle .
$$
$\Lambda$ 为真长度，$Z,Z_v$ 为[特征线稿](characteristic.md)的正长度剪切波，$\mu$ 是共同位置概率。令 $G_g=\mu(g)$。对实 $f\in C_c^\infty(\mathbb R^\times)$ 写
$$
                 W_v=(M/v)\mathscr R(v) f(L_v)Y_v .
$$
在同一切线，任意有界连续 $F$ 都满足
$$
 \boxed{\quad
    \lim_{v\to+\infty}\langle W_v,F(\Lambda) W_v\rangle
       =\langle Z,F(\Lambda)G_{f^2}Z\rangle .
      \quad}                                                       \tag{2}
$$
右端按正长度带趋于全轴。对实 $F$，右边是一份正测度对 $F$ 的积分。输出可先删去 $M\le Cv$ 的任意固定倍低段，还可在最终极限中删去 $M>Kv^2$ 后送 $K\to\infty$。若 $X$ 非固定，适当选 $f$ 时右方质量严格正。输入 $Y_v$ 可事先在 $\Lambda\le C_0(\log v)/v$ 光滑截断，仍给同一极限。因而即使只测试 $\Lambda$ 位于固定正距的输出，实际换轴和自旋窗也要把一份越来越短的输入送到可见强度。这里 $M/v$ 作用于输出，输入规范按 $D_v$ 图读。

## 2　为何两条自旋半轴都要求无穷秩

用 02 [质量联合 (1)–(6)][joint]与[全偶无原子][atom]、[逐条范围][scope]。在共同谱上位置概率没有原子，故该稿的原子权 $W$ 恒零。这也适用于正长度上的 $Z$，先作长度紧带截断即可。令 $T=2MS/(1+M^2)$，记
$$
  d\omega(m,j)=(1+m^2)\|\mathbf1_{S=j}u(m)\|^2dm
$$
并对整数 $j$ 求和。因换轴交换两个自旋符号，用上述联合式于 $U_1$ 得，对任意 $0<a<b\le\infty$、$C<\infty$，两符号各有
$$
 \begin{aligned}
 R\,\omega(aR<\pm T\le bR)&\longrightarrow
                 (B/\pi)(a^{-1}-b^{-1}),\\
 R\,\omega(aR<\pm T\le bR,\ M\le C)&\longrightarrow 0 .            \tag{3}
 \end{aligned}
$$
第二行只需用在 $r=(1+M^2)^{-1}$ 上于零附近为零、在 $M\le C$ 为一的连续窗。

在 $I$ 上 $2M/(1+M^2)$ 有正下界，故 (3) 第二行给 (1) 第一行。任取 $K>A$，在 $M>2K$ 且 $\pm T>R/K$ 时必有 $\pm S>R$。由 (3) 用门槛 $R/K$，(1) 第二行的下极限至少为 $KB/\pi$。最后任意增大 $K$ 即得发散。这一步不能将质量上端先固定。

说明有限维问题中的量词。令 $u_0=\mathbf1_{\pm S>R_0}u$，$R_0$ 固定。假如 $u_0(m)$ 在某个正质量开段几乎处处属于一份固定有限维空间，便在全轴如此。确实 02 [换轴导数稿的全局图解析性][speed] 给
$p\mapsto u_0(\cdot/p)$ 在 $L^2(dm;\mathcal N)$ 中实解析。投到该空间的正交补再限制到严格内段，在 $p=1$ 的邻域恒零，故对所有 $p>0$ 恒零。用正有理倍率覆盖全轴。令 $\mathcal E$ 是全轴的本质张成，取某个紧区间 $I$ 使
$$
      C_I=\int_I(1+m^2)|u_0(m)\rangle\langle u_0(m)|\,dm
$$
在 $\mathcal E$ 上严格正定。任意非退化正紧段都可以，理由同上。换成全轴给 $C_\infty$，则 $C_\infty\le c C_I$。对 $R>R_0$ 用 $C_R$ 测这两个迹，立即违反 (1)。这也说明仅假设这个正算子序时，有限秩前提可完全删掉。最后对固定 $m>0$ 将 $p$ 换成 $m/p$，保零测集，得到第 1 节的逐质量表述。对任何共同可测版本用 Fubini 及可数的有理区间、整数门槛即可。

## 3　保留换轴前的长程位置信息

这里回到单切线，不用反例测度。由 02 [逐枚角尾 (1)–(3) 及其后][tail]，在 $D_v$ 图内
$$
    \mathscr R(v) f(L_v)Y_v
       =-G_{f(x)e^{ivx}} Z+O_f(v^{-1/2}).                           \tag{4}
$$
原式中的额外有理波只含自旋 $\pm2$，故当 $v$ 充分大时被 $f(L_v)$ 准确杀去。记右端主向量去掉负号为 $k_v$。同稿 (2) 及[质量联合逐条版][joint]给
$$
  \|D_v k_v\|^2\to c_f=\int f^2d\zeta_X,\qquad \|k_v\|\to0 .
                                                                    \tag{5}
$$
这里再次用无原子。下面不能直接把 $Z$ 当作普通输入去引用[高质量调制][hel]。

取 $\chi_n(\Lambda)=\cos\theta_n(\Lambda)$，其中 $0\le\theta_n\le\pi/2$ 光滑，在 $[1/n,n]$ 为零，在 $[1/(2n),2n]$ 外为 $\pi/2$。令 $z_n=\chi_n Z$，由[正长度调和波][harm]的内部质量型，$z_n\in\operatorname{Dom}M$。由 02 [质量型 (1)–(3)][mass]和真长度的乘子公式，固定 $n$ 时
$$
  \|M\chi_n k_v\|^2+\|M\sin(\theta_n) k_v\|^2
                  =\|M k_v\|^2+O_n(\|k_v\|^2).                    \tag{6}
$$
具体地，$\Gamma_\Lambda=1$ 于正长度，平方和公式的余项为 $\|\theta'_n(\Lambda)k_v\|^2$。对普通输入 $z_n$ 用[高质量调制 (2)–(5)][hel]，
$$
       \lim_v \|M\chi_n k_v/v\|^2
                    =\langle z_n,G_{f^2}z_n\rangle=:c_{f,n}.
$$
该稿两符号取均方。这里可对单个符号直接用质量型的实虚两窗及实结构，因 $z_n$ 为实向量，位置乘子对实窗保持实性，正负调制的质量范数相等。也可用 $Z$ 的调和波实结构，见[逐枚角尾 (2) 后][tail]。因 $1-\chi_n=\tan(\theta_n/2)\sin\theta_n$，前一因子模至多一且质量图只多固定 $C_n$ 倍普通范数，(5)–(6) 给
$$
       \limsup_v\|M(k_v-\chi_n k_v)/v\|^2
                    \le c_f-c_{f,n}\ \longrightarrow 0.            \tag{7}
$$
这就允许在普通输出范数中先固定 $n$。对 $z_n$ 的输出由[高质量调制 (15)–(16)][hel] 得 $M/v^2$ 紧，且 $M/v$ 逃出每个固定紧段，去掉截断靠 (7)。

对光滑紧支于正长度的 $F$，按[高质量调制 (17)][hel] 的同一证明，
$$
    v^{-1}[M,F(\Lambda)]\chi_n k_v\longrightarrow0 .
$$
说明换乘子的合法性。该稿只用有界乘子保持质量图及 $|\langle w,i[M^2,F]w\rangle|\le C\|w\|\|Mw\|$，二者由 $\Gamma_F=|F'(\Lambda)|^2$ 成立。对 $D=(1+M^2)^{1/2}\le v^3$ 的输出，同稿预解积分给上盖 $C_F((1+\log v)\|\chi_n k_v\|+v^{-3}\|D\chi_n k_v\|)$，除以 $v$ 即可。高端对 $M F\chi_n k_v/v$ 用固定输入 $F z_n$ 的二次紧性，对 $F M\chi_n k_v/v$ 先截输入到 $D\le v^{5/2}$，再用保持质量图及二次紧性。于是对实 $F$ 再以 $Fz_n,z_n$ 极化，得到 (2) 的截断版本。让 $n\to\infty$ 用 (7)。总质量由 (5) 收敛，所得极限测度完全支在开正半轴，故从紧支测试延至全部有界连续函数。复测试用线性延拓。

## 4　真长度的远距离转移

令 $\chi$ 为零附近到一的紧平台，$0\le\chi\le1$，在 $[0,1]$ 为一、在 $[2,\infty)$ 为零。代入
$$
    \widetilde Y_v=\chi(v\Lambda/(C_0\log v))Y_v .
$$
固定足够大 $C_0$ 有
$$
       \|D_v(Y_v-\widetilde Y_v)\|=o(1),\qquad
              \|D_v\widetilde Y_v\|\lesssim\sqrt v.
                                                                    \tag{8}
$$
确实对 $a(\Lambda)Z_v$，若光滑 $a$ 支在正长度内，用正长度调和式 $(M^2+v^2)Z_v=0$ 及双交换子给
$$
       \|D_v a Z_v\|^2=v^{-2}\|a' Z_v\|^2.
$$
这是特征线稿第 1 节能量计算的对角版本。取 $a=(1-\chi(v\Lambda/(C_0\log v)))v^2\Lambda^2/2$，导数至多 $C v^2\Lambda$，由 02 [正长度尾 (2)][zero] 在 $\Lambda>l$ 的范数上盖 $Cl^{-1/2}e^{-vl/2}$，按倍长段求和即得第一式，长端外截断同一估计去掉。未截断项由特征线稿中 $Y,Y$ 的能量式上盖。

若 $X$ 非固定，由[相对比较][rel]、[特征线 (6) 后](characteristic.md)可取 $c_f>0$。因此可选 $0<r<s<\infty$ 使
$$
 \boxed{\quad
    \liminf_{v\to\infty}
     \|\mathbf1_{r<\Lambda<s}(M/v)\mathscr R(v)f(L_v)\widetilde Y_v\|
                  >0 .
     \quad}                                                        \tag{9}
$$
这里先做换轴与角窗，再测真长度。输出还可在测真长度前先截到 $Cv<M\le Kv^2$，任取固定 $C$ 和充分大固定 $K$，因为范数损失在 (7) 后已经控制。不是把三个投影当作对易投影使用。

这个质量上盖也能传回 (3) 中总量可以无穷的中心测度。对任意 $0<a<b<\infty$，
$$
    \boxed{\quad
     \lim_{K\to\infty}\limsup_{R\to\infty}
            R\,\omega(aR<\pm T\le bR,\ M>KR)=0 .
           \quad}                                                   \tag{9a}
$$
为看清换算，取 $f$ 为实光滑窗，在所需的有号段上为一，支集紧且避开零。按 $L_1=-T$ 选择其符号。置
$$
   A_R(X)=\|D_R f(L_R)U_{R,X}\|^2,\qquad
   A(X)=\int f^2d\zeta_X .
$$
由 (4)–(5) 及剪切校正的自旋支撑，$A_R\to A$ 逐条成立。又由 02 [逐枚角尾 (6)][tail] 及不变性，
$$
       \int A_R\,d\pi_*
           \longrightarrow (B/\pi)\int f(x)^2\,dx/x^2
           =\int A\,d\pi_*<\infty .
$$
故有 $L^1$ 收敛，对 $\min(A_R,A)$ 用支配收敛即可。设 $A_{R,K}$ 在 $A_R$ 的平方范数中加入 $M>KR^2$。由 (5)、(7) 后的紧性及换轴对易质量，逐条有 $\lim_{K\to\infty}\limsup_R A_{R,K}=0$。上界 $A_R$ 已有 $L^1$ 收敛，故可先对 $\min(A_{R,K},A)$ 使用反向 Fatou，再送 $K\to\infty$。最后 $U_R(m)=u(m/R)$，把输出质量 $m$ 换为 $R m'$ 后恰有
$$
       \int A_{R,K}\,d\pi_*
          = R\int_{M> KR} f(-T/R)^2\,d\omega .
$$
这给 (9a)。于是对任意固定 $H>0$，在上述角窗中可再限
$HR<\pm S\le K'R^2$，先送 $R\to\infty$ 再令 $K'\to\infty$，(3) 首行的极限不变。确实在 $M>\max(1,2H/a)$ 上有 $M/2\le S/T\le M$，使用 (3) 第二行和 (9a) 即可。此处没有给出质量相对于 $R$ 的正比例下界。

## 5　单个质量上还可以直接反测两枚剪切投影

这个检验和 (1) 分开工作。即使只保留各质量上的向量长度、容许在任意重数中重新布置方向，它也排除了[两偏振稿末节](polarization.md)给出的具体表。采用[延迟稿](delay.md)的 $V^o,K_\pm,S_\pm,F_\pm$，按原文未优化的版本。在单条切线上记
$$
 c_q(m)=\frac{q^2}{m^2+q^2},\quad
 s_q(m)=\frac{mq}{m^2+q^2},\quad
 r_p^t(m)+i r_p^w(m)=\frac{p^3}{(p+im)^3}.
$$
这两枚 $r$ 是特征线稿 $R_p$ 的实系数。为免把真实非平坦谱的附加项丢掉，先写出精确式。沿用特征线稿的实内积，令 $a_p^e,a_p^o$ 为 $U_p$ 在 $J_t,J_w$ 上的实投影系数，取在各自的 $L^2(dD_X)$ 中。则
$$
 \boxed{\begin{aligned}
  \int c_q a_p^e\,dD_X
       &= B_p-\tfrac{p^2}4(K_++K_-)(p,q)+\int c_q r_p^t\,dD_X,\\
  \int s_q a_p^o\,dD_X
       &=\tfrac{p^2}4(K_+-K_-)(p,q)+\int s_q r_p^w\,dD_X .
 \end{aligned}}                                                     \tag{10}
$$
直接把 $U_p=(p^2/2)\Lambda^2 Z_p+R_p$ 配到两枚测试。使用
$J_t c_q=Z-(Z_q+Z_{-q})/2$ 和 $J_w s_q=(Z_q-Z_{-q})/2$，第一式中 $Z$ 项按[特征线 (3)](characteristic.md)读。长度截断按该稿的配对传递。两条式子各自唯一确定投影。确实，若某系数给出零变换，则固定一个 $q_0>0$，以对应测试乘该系数和 $dD_X$ 得有限有号测度。其总质量为零，取另外参数与固定测试之比得每枚 $(m^2+q^2)^{-1}$ 的积分为零。由有理部分分式、差商和紧化半轴上的代数稠密，测度为零。两枚固定测试在 $m>0$ 上均严格正。

当剪切谱本身是 $(2a/\pi)dm$ 时，代入正弦、余弦 Plancherel 有
$$
 \int c_q a_p^e\,dD_X=B_p-\tfrac{p^2}4(F_++F_-)(p,q),\qquad
 \int s_q a_p^o\,dD_X=-\tfrac{p^2}2\langle V_p^o,V_q^o\rangle.
                                                                    \tag{11}
$$
事实上 $S_\pm$ 分别为 $(1\pm1)a\int_0^\infty t^2 f_p(t)f_q(t)dt$，$f_p=p e^{-pt}$。而 $r_p^t,-r_p^w$ 分别为 $(p^2/2)t^2 f_p$ 的余弦、正弦变换。故这些项恰好抵消。式 (11) 也适用于有限测度平均后的两条投影，取对角嵌入及相应平均数据，先用 (10) 的线性形式再平均。

在两偏振稿的例中，$a=4$，取 $p=1$。两式右端分别为
$$
                \frac q{1+q}+\frac{2q}{(1+q)^3},
                   \qquad -\frac{2q}{(1+q)^3}.
$$
由 (11) 与唯一性，普通 $dm$ 规范下要求的方向投影分别为
$$
 \begin{aligned}
  \sqrt{8/\pi}\,a_1^e(m)
       &=\frac1{\sqrt{2\pi}}\left[
          \frac1{1+m^2}+\frac{2(1-3m^2)}{(1+m^2)^3}\right],\\
  \sqrt{8/\pi}\,a_1^o(m)
       &=-\frac1{\sqrt{2\pi}}\frac{2m(3-m^2)}{(1+m^2)^3}.
 \end{aligned}                                                       \tag{12}
$$
这是 $(1+t^2)e^{-t}$ 和 $-t^2 e^{-t}$ 的未归一余弦、正弦变换再除以 $\sqrt{2\pi}$。第一条在 $m\downarrow0$ 时趋于 $3/\sqrt{2\pi}$，该例的**整个偶向量**范数却趋于 $\sqrt{2/\pi}$。第二条绝对值在低质量为线性，在高质量为 $m^{-3}$ 阶；该例的整个奇向量范数在两端分别为二次及 $m^{-4}$ 阶。三处均在开区间违反正交投影的范数上界。这排除任何保留所给逐质量奇、偶范数的换方向补全。若只留下两槽积分并重新选择质量分布，此试验不作排除。

(1) 排除了有限方向的逐质量实现，(9) 则要求在真长度坐标中有大比例的跨距。两条仍有明确的缺口。满空间在固定质量上的重数可以无穷，尚无 (1) 后的正算子序。$S$ 与 $\Lambda$ 也没有被证明强对易，不能把换轴当作只由 $M$ 生成的短时间传播来反驳 (9)。这两条尚未解出 C。

[spin]: ../../20261211-ising-c4-02-entropy/balance/spin.md
[speed]: ../../20261211-ising-c4-02-entropy/infinite/speed.md
[joint]: ../../20261211-ising-c4-02-entropy/review/joint.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/exclude.md
[scope]: ../../20261211-ising-c4-02-entropy/infinite/scope.md
[tail]: ../../20261211-ising-c4-02-entropy/tail.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[harm]: ../../20261211-ising-c4-02-entropy/harmonic.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[rel]: ../../20261211-ising-c4-03-even-channel/ray/relative.md
[hel]: ../../20261213-single-source-dynamics/work/helicity.md
