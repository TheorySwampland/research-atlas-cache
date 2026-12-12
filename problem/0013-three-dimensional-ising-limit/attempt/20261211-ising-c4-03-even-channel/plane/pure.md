# 光滑预测函数的切向链式作用

用 [混合镜奇消去](mixed.md)、[两端分部积分](chain.md)、[任意平面速度](velocity.md) 以及其中引用的候选结果。取 $u=(u_{F_i})_{i=1}^n$，$F_i$ 为有界正高度紧支读数。$\Psi$ 在包含 $u$ 值域的一枚闭长方体邻域上 $C^3$，必要时先作有界光滑截断，使三阶以内各阶导数有界。下文各误差常数允许依赖这一范数和给定的正高度余量，不涉及原始面磁场作为 $\Psi$ 的独立变量。

仍以 $v$ 表光滑紧支切向速度，$R(v)=\sum_a\mathcal R_a(v_a)$，$w_v(x,y)=(v(x)-v(y))\cdot(x-y)$。采用 [速度稿](velocity.md) 的记号。则
$$
 \boxed{\quad
    \mathfrak D_v(\Psi(u))=-E\sum_i \Psi_i(u) R(v)u_{F_i}.
        \quad}                                                     \tag{1}
$$
其中 $\Psi_i$ 表偏导，$\mathfrak D_v$ 左侧是 $\mathscr C(w_v)$ 的截断配对极限。等式也适用于仿射 $v$。更准确地，对整张面作面积积分，有
$$
 \begin{aligned}
 \mathfrak D_v(\Psi(u))=
     E\iint &w_v(x,y)\, k(x,y)
      \Big[\sum_i\Psi_i(u)c_{F_i}(x,y)\\
       &+\sum_{ij}\Psi_{ij}(u)D_xF_i\,D_yF_j\Big]
                              M_2(dx)M_2(dy).
 \end{aligned}                                                     \tag{2}
$$
第一行按**先面平均、后积分**理解，平均后的有号密度绝对可积。符号和单位同 [双端稿 (1)](chain.md)。式 (1) 是配对公式，没有将 $\Psi(u)$ 点态乘积自动放入 $R(v)$ 的算子域。

## 二次偏极化消去

固定 $a=1,2$。记 $T_t=T_{3a}(y,t)$，对 $y$ 在紧集内有
$$
 \boxed{\quad
 \left|2 E[T_t\Psi(u)]
           +\sum_i E[\Psi_i(u)\Gamma_\xi(T_t,F_i)]\right|
                                         \le C t^\epsilon .
       \quad}                                                     \tag{3}
$$
取 $t$ 小于各读数最低高度的固定小倍，$T_t$ 用半径 $t/8$ 内分离壳表示。以下记左侧取绝对值前的表达为 $J_t(\Psi)$。它对 $\Psi$ 线性，也可代入系数为面函数的多项式，偏导时保持这些系数不动。

对二次以内多项式 $P$，置 $P^{\rm pol}(z,w)$ 为两组变量中分别仿射、对两组对称、在 $z=w$ 时为 $P(z)$ 的偏极化。例如 $z_i z_j$ 给 $(z_i w_j+z_j w_i)/2$。以 $F=(F_i)$，有恒等式
$$
      J_t(P)=E[(T_t-T_{-t})P^{\rm pol}(F,\theta F)] .              \tag{4}
$$
确实给定面后上、下独立，$\theta T_t=-T_{-t}$。将右边展开，$\theta F$ 可在第一项换成 $u$，第二项经反射给同一值。用 $P^{\rm pol}(F,u)=P(u)+\frac12\sum P_i(u)(F_i-u_i)$ 即得 (4)。

将水平原点移到 $y$。对 $t\ll s$，写 $u^{>s}=E[F\mid\xi_{P\setminus Q_s}]$，$P_s$ 为在 $u^{>s}$ 处的二次 Taylor 多项式。取 $1<p<4/3$ 不超过严格自由壁指数。由 [混合分部积分 (3)](../boundary.md)，
$$
   |u-u^{>s}|\le C s^p,\qquad
           |\Gamma_\xi(T_t,F_i)|\le C t^{-3}s^p
                              \quad(s\ge32t,\ s\ll1).
$$
第二式也可直接把 $F_i$ 投到半径 $2s$ 的侧顶面，减去给出同一底面的常数后用壁臂。于是
$$
                   |J_t(\Psi-P_s)|\le C t^{-3}s^{3p}.              \tag{5}
$$

从 $s=32t$ 起按二幂望远镜至固定小尺度。考察 $P_s-P_{2s}$。其系数只读半宽 $s$ 以外的面记录。因此在 (4) 中可将 $T_t-T_{-t}$ 换成半径 $s/4$ 左右的**同一张**完整壳上的代表，范数至多 $Ct s^{-4}$，按 [点壳导数 (1)](../../20261211-conformal-locality/local/point.md)。给出整面和这张壳，$F,\theta F$ 的预测记为 $g^+,g^-$。它们相互条件独立，且
$$
                         |g^\pm-u|\le C s^p .
$$
此处只须振幅上界。可先给出完整的坐标立方表面和底面，预测上盖从原格按半盒的极端图样影响传递。具体地，用有限有界柱测试乘在给定表面的两侧，格上侧顶面所能产生的最大影响是 $C s^p$。对固定底面的可测项用整面强收敛，对表面迹用共同收敛，再按单调类传到给出两份资料的条件均值。点壳代表如先取得球壳，可再投到稍大的立方表面，因其与远端资料间分隔。两侧条件独立也由给出整面后的独立性，因为新增记录分属各侧。

由偏极化，(4) 中的 $P_s-P_{2s}$ 在此条件下换成对 $g^+,g^-$ 的偏极化。该值绝对值至多 $C s^{3p}$。确实在 $u$ 处两个 Taylor 多项式的函数值之差、梯度之差、Hessian 之差依次至多 $C s^{3p},C s^{2p},C s^p$，代入距 $u$ 至多 $C s^p$ 的两个向量即可。于是每档费用至多 $Ct s^{3p-4}$。末档直接用 (4) 与固定壳的 $O(t)$ 位置差。结合 (5)，得 (3)，可取 $\epsilon=3p-3$。

因而由 [切向通量的二次极限](../../20261211-conformal-locality/choice/comparison/flux.md)，
$$
   2\lim_{t\downarrow0}\int v_a(y) E[T_{3a}(y,t)\Psi(u)]\,d^2y
              =-E\sum_i\Psi_i(u)\mathcal R_a(v_a)u_{F_i}.           \tag{6}
$$

## 双点核的可积性

[混合消去 (1)](mixed.md) 已给 (2) 中 $c$ 项。对 Hessian 项，两组梯度按 Cauchy 或直接用下面的上盖。写 $d=|x-y|$，$s=\min(1+|x|,1+|y|)$。则在对角外，
$$
 \frac{E[k(x,y)|D_x F_i D_y F_j| M_2(dx)M_2(dy)]}{d^2x\,d^2y}
   \le C\begin{cases}
       d^{-3}s^{-3-2p}, &d\le c s,\\
       s^{-3}d^{-3-2p}, &d>c s .
   \end{cases}                                                     \tag{7}
$$
第二行若第一端离原点更远，交换 $x,y$。两式均只须在固定支撑几何下使用。乘 $d^2$ 后可积，因每个二幂档的面积至多 $C s^2 d^2$。

证明时在 (7) 左侧以 $h,l\ll\min(d,1)$ 的有限磁窗逼近，得到
$$
 d_2(h)d_2(l) E\!\left[
   \Gamma_\xi(B_h^x,B_l^y)
      |\Gamma_\xi(B_h^x,F_i)\Gamma_\xi(B_l^y,F_j)|\right].
$$
在 $d\ll s$ 的几何，沿用 [两点核稿 (4)](../../20261211-ising-c4-05/energy/kernel.md) 的 $U,V$ 为到距离 $c d$ 的近端振幅，$D_*$ 为两点所在的合并盒从距离 $K d$ 至 $c's$ 的振幅。三个协方差依次至多 $C UV,C U D_*s^{-p},C V D_*s^{-p}$。最后 $s^{-p}$ 在 $s$ 大时来自先在 $F_i,F_j$ 一侧用半宽 $c's$ 的半盒替身，$s$ 有界时调整常数。三份振幅读取互隔底面区域，平方均值的乘积至多 $C(h/d)^3(l/d)^3(d/s)^3$，见 [真实二阶](../../20261211-ising-c4-05/second.md)。在 $s\lesssim d$ 时，先在 $x,y$ 分别取到 $c s,c' d$ 的振幅 $U,V$，得三个上盖 $C UV(s/d)^p,C U s^{-p},C V d^{-p}$。前式的额外因子在 $s\ll d$ 时由 $x$ 一侧再从 $s$ 到 $d$ 的固定面壁臂取得。按两端分开后的真实二阶估计，乘回单位即得 (7)。可先在原格作每份上盖，在固定两小端尺度传到切线，最后用 [双端稿](chain.md) 的测度收敛。于是该稿 (1) 可在 $w_v$ 下去掉两端及对角截断，得 (2)。

## 法向真空配对

记 $U(q,t)=\int q(x) E[T_{33}(x,t)\mid\xi]d^2x$，$L_g=-\mathcal R_3(g)$。写
$$
                     I_t(q,g)= E[\Psi(u)L_g U(q,t)] .
$$
对固定 $t>0$ 和紧支光滑 $q,g$ 有
$$
 I_t(q,g)=\lim_{h\downarrow0}d_2(h)
        \int g(y)\,E\left[\Gamma_\xi(B_h^y,T(q,t))
                    \sum_i \Psi_i(u)\Gamma_\xi(B_h^y,F_i)\right]d^2y .
                                                                    \tag{8}
$$
由 [单端分部积分 (1)](../boundary.md) 即得，推广到光滑函数同 [双端稿](chain.md)。在固定分离区，$t\downarrow0$ 时 $L_g U(q,t)\to-C(g,q)$ 于二次空间，见 [双通量 (2)](pair.md)。对两点权先在固定 $t$ 用 (8) 延拓，再用 [混合消去 (2)](mixed.md) 去对角，得
$$
                    \lim_{t\downarrow0} I_t(w_v)
                                  =-\mathfrak D_v(\Psi(u)).        \tag{9}
$$
这里先取 $v$ 紧支。详述延拓。若 $W(x,y)$ 在对角有二次零点，对水平距离 $d$ 的壳，$q(x)=W(x,y)$ 的尺度范数至多 $Cd^2$，故 (8) 里的密度为 $O(d^\epsilon)$，对所有 $d\gtrsim t$ 的档成立。距离小于 $2t$ 的光滑剩余项在高度 $t$ 有竖直间隙，取 $d=t$ 仍成立。只需固定 $t$ 后将 $h$ 取到小于所有这些档，在固定紧集按光滑分割及张量积逼近即可。对角外的 Fourier 分解与传极限同 [速度稿](velocity.md)。远处尾部亦见该稿 (3) 前的两档。具体地，(8) 中 $|\Psi_i|$ 有界，故用两次二次范数的上盖不受影响。若 $x$ 在固定紧集、$y$ 在远距 $R$ 环带，第一份条件协方差二次范数由 [远投影 (1)](../../20261211-ising-c4-05/energy/profile.md) 至多 $C(h/R)^{3/2}$，第二份至多 $C(h/R)^{3/2}R^{-p}$，再付权和面积 $C R^3$ 即为 $O(R^{-p})$。若 $x$ 在远距 $R$ 环带且 $y$ 在紧集，第一因子连一次权及水平积分至多 $C(h/R)^{3/2}$，第二因子至多 $C h^{3/2}$。两种尾都可和，且这里 $d_2(h)\asymp h^{-3}$。

为展开 $w_v$，需要对固定紧支 $g$ 有
$$
                 I_t(1,g)=I_t(x_a,g)=0                            \tag{10}
$$
（真空权取大截断极限）。给出将这一步从单个预测推广到 $\Psi$ 的说明。按 ising-c4-05 [链式法则 (1)](../../20261211-ising-c4-05/energy/chain.md) 的乘积求导，
$$
 I_t(q,g)=E[U(q,t)\,V],\qquad
 V=\sum_i\Psi_i L_g u_{F_i}
       -\sum_{ij}\Psi_{ij}\int g D_yF_i D_yF_j M_2(dy).
$$
确实在 $\Psi_i U(q,t)$ 上使用一次链式法则再求和即可。$V$ 在二次空间有局部逼近速率 $\|V-\Pi_R V\|_2\le C R^{-\gamma}$，$\Pi_R$ 表给出半宽 $R$ 面片。对第一项，$u_i$ 有 [整面到面片的上确界误差](../../20261211-conformal-locality/choice/comparison/remote.md)，$L_g u_{F_i}$ 的二次逼近如 [伸缩通量稿减去仿射项一节](../../20261211-ising-c4-05/energy/trace.md)。对第二项，先以 [随机测度 (1)](../../20261211-ising-c4-05/energy/measure.md) 在小尺度 $h=R^{-\lambda}$ 作幂速二次逼近。每个有限 $h$ 的 $B_h^y$ 可用上界一致的正高度壳替身，与 $F_i$ 仍分离，故各份协方差中用面片替换整面只花 $O(R^{-p})$。乘回 $d_2(h)\lesssim h^{-3}$ 后仍有正幂，只需 $\lambda>0$ 足够小。$\Psi_{ij}$ 有界且 Lipschitz。由此得到所需速率。按同一伸缩通量稿，先对局部面函数由刚体 Ward 得 (10)，再用质量谱给一次权的第 $R$ 个远环真空预测二次范数至多 $C_t\sqrt{1+\log R}$，与上述面片逼近及分离混合求和即可。未假定 $V$ 是正高度预测。

## 旋转取出切向插入

由 (9)–(10) 展开 $w_v$，
$$
       \mathfrak D_v(\Psi(u))
            =\lim_{t\downarrow0}\Big[-I_t(x\cdot v,1)
                                      +\sum_a I_t(v_a,x_a)\Big].
$$
第二变量常数、一次权由正高度通量的远环和式给出。现在直接在 $U(q,t)$ 所代表的正高度插入上作刚体运动。取 $-A$ 为高度平移导数。$\mathcal R_3(x_a)$ 的旋转速度为 $(V_3,V_a)=(x_a,-t)$，在 $T_{33}$ 的方向上还出现两份 $-T_{3a}$，因为 $e_3$ 转向 $-e_a$。故
$$
 \begin{split}
 L_1 U(q,t)&=-\partial_t U(q,t),\\
 L_{x_a} U(q,t)&=-\partial_t U(x_a q,t)
            -t\,U(\partial_a q,t)
            +2\int q(y) E[T_{3a}(y,t)\mid\xi]\,d^2y .
 \end{split}                                                       \tag{11}
$$
一阶项 $-tU(\partial_a q,t)$ 是将插入位置的 $t\partial_a$ 水平分部积分。为严格解释，可先与任意正高度预测 $u_G$ 配对，按仿射算子的对称性将刚体运动移到 $G$；用 [速度稿 (3) 后](velocity.md) 的分离旋转计算即得同式。该域稠密，右侧在固定正高度是二次向量。

于是高度导数抵消，$t U(\operatorname{div}v,t)$ 按 [质量谱 (6)–(7)](../../20261211-conformal-locality/choice/comparison/mass.md) 在二次中趋零。余下 $2\sum_a\int v_a E[T_{3a}\Psi(u)]$ 的极限由 (6) 即得 (1)。若 $v$ 是仿射，先对大截断应用该式。截断后的 Lipschitz 常数一致，可由 (1) 型核上盖即 [混合消去 (1)](mixed.md) 和本页 (7) 对左侧支配收敛。右侧由 [边界通量稿](../../20261211-conformal-locality/choice/comparison/flux.md) 的仿射尾上盖收敛。

## 可用范围

(1) 对单磁预测 $m_h(\phi)$ 本身右侧为零。对这些读数的任意光滑函数，令每个 $h>0$ 先固定，再按 [单腿二次展开](strong.md) 送 $h$ 趋零，完整的一阶项带有 $q_X(h)$。下游若将 $m_h$ 换成原始面窗，必须核对接触项。式 (1) 本身未证明 $E R(v)u_F=0$。
