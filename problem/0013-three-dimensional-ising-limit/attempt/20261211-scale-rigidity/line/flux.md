# 薄正源磁荷的平面位移与逐对非负核

取一枚实际磁切线 $X$，记 $K(d)=g(d)^2$，$K_0(d)=-K'(d)/d$，滑动幂为 $1/2<\alpha\le\beta<3/4$。采用 t16w [平面压强 (1)–(2)][plane]与[反号单流删除 (1)][del]、c4-10 [根分量半径尾 (4)][arm]、t16v [低维磁荷 (1)–(5)][charge]与[外图幅度][diff]。均按候选输入。远端取在同一平面，归一化用 c4-10 [面远端 (2)][far]。已有的[凸梯度拉开][open]用于特定平面运动。以下给任意平面运动的局部估计，特别允许测度本身的磁方差发散。

## 适用测度与结论

令 $\mu$ 为一张平面上的非负紧支有限测度，$\mu(B(x,r))\le Cr^D$ 于 $0<r\le1$，$D>\beta$。$T_\theta$ 为光滑平面运动，$\theta$ 在紧区间内，对支撑有共同双 Lipschitz 控制，速度场 Lipschitz 一致有界。记 $d_\theta(x,y)=|T_\theta x-T_\theta y|$，$\mu_\theta=(T_\theta)_\#\mu$，$Q$ 为[实源磁荷][charge]，满足 $DQ(0)[\mu]=|\mu|$。则 $Q(\mu_\theta)$ 绝对连续，且存在非负对称可测核 $N_\theta(x,y)$，使几乎处处有
$$
 \boxed{\begin{aligned}
  \frac{d}{d\theta}Q(\mu_\theta)
     &=\tfrac14\iint \partial_\theta(d_\theta^2)
                                   N_\theta(x,y)\,d\mu(x)d\mu(y),\\
  0\le N_\theta(x,y)
     &\le K_0(d_\theta)\min\{Q(\mu_\theta),C/g(d_\theta)\}.
 \end{aligned}}                                                     \tag{1}
$$
核按离开对角的弱极限选取。这里不主张一般奇异源有唯一的逐点版本。运动可以只在参数支撑上给出，例如光滑嵌入弧上的弧长参数运动，只需双 Lipschitz 控制及速度差的相应上盖。

特别有
$$
 \left|\partial_\theta Q(\mu_\theta)\right|
   \le C \sup_{x\ne y}|\partial_\theta\log d_\theta(x,y)|
                      \iint g(d_\theta(x,y))\,d\mu(x)d\mu(y).        \tag{2}
$$
若每对距离均非减，则 $Q$ 非减。对具有统一上下 $D$ 维质量的源，送强度到无穷，按[硬钉传递][hard]及[强度近似][charge]，支撑的硬磁荷亦非减。此处没有把 (2) 直接送到无穷，它在源强度上是二次的。

## 远端变化的符号和小尺度费用

先取 $h$ 为固定的非负有界面密度，$\varphi_L$ 为距支撑 $L+O(1)$ 的同面远端光滑概率密度。令 $m_L(h)=E_h X(\varphi_L)$，$E_h$ 为正实倾斜。写 $R_h(x,y)$ 为[平面压强][plane]中强度平方取一的双法向核，距离 $d=|x-y|>0$。则
$$
       N_{h,L}(x,y)=-\frac{\partial_{\varphi_L}R_h(x,y)}{K(L)}
              \ge0,\qquad
       N_{h,L}(x,y)\le R_h(x,y)\frac{m_L(h)}{K(L)} .               \tag{3}
$$
在原格[单流公式][del]中给原图 $G$、删图 $G'$，微分归一化配分之比得到原来权重乘 $m_{L,G'}(h)-m_{L,G}(h)$。GKS 给这个差非正，且其相反数至多 $m_{L,G}(h)$。先保留两枚镜奇端正高度，固定格极限和远窗，最后送高度到零。各阶剩余面腿由 t16w [半差上盖 (3)][edge]传递，固定 $h,L$ 的强度微分也可用这一上盖和原点展开后分子分母的整收敛。

为进一步证明
$$
                   N_{h,L}(x,y)\le C K_0(d)/g(d),                 \tag{4}
$$
可令远窗改取半径为 $cL$ 的宽窗，中心距原点 $L$，$c<1/8$ 固定，分母按 $K$ 对该窗的真实平均，仍与 $K(L)$ 可比。此归一对紧区磁荷有同一极限，见[远端稿][far]和[根尾稿][arm]。$L$ 取比支撑直径和位置上界充分大。用两个小于 $d/8$ 的正高度作镜奇半差，按无场半差二点归一化，取删图所删两枚镜像分量的覆盖半径 $S$，以下先在格上再按[根尾 (4)][arm]的极限次序使用
$$
                 \Pr(S>s)\le C(d/s)^{2\alpha}\quad(s\ge C_0d).
$$
若 $S\ll L$，在半径 $2S$ 处给出边界。外侧图相同，两个条件磁化的差由全部正负图样的振幅上盖，DSS 可去掉外区共同实场。[单盒远端估计][hit]给此振幅在切线单位下至多 $C K(L)/g(S)$。剩下 $S$ 与 $L$ 可比或更大时，$m_{L,G}-m_{L,G'}$ 直接以 $m_{L,G}$ 上盖，固定正源的全部支撑可钉正，故至多 $C g(L)$。这也有 $C K(L)/g(S)$ 的上盖。两个估计均按实际物理半径在原格取整后用滑动幂换算。

删图的归一配分比在非负场下至多为一。由 $1/g(S)\lesssim (S/d)^\beta/g(d)$ 和 $2\alpha>\beta$ 可求和，得 (4)。严格地，固定 $d,L$ 后先在 $S$ 的有限档上按根尾稿取上极限，在最后的 $S\gtrsim L$ 用一份尾概率乘 $C/g(L)$ 即可。无需有连续的随机删图。由此 (3) 和 (4) 可同时用于任意大的固定强度。

## 运动公式

对光滑非负面密度 $h$ 的运动，按[面压强 (2)][plane]对 $\log M(h+t\varphi_L)$ 作形状微分，再在 $t=0$ 微分。远窗不移动。由 (3)，两端都在本地的贡献除以远端二点后就是 (1) 第一行，核用 $N_{h,L}$。其余一腿在远窗，变动的平方距离至多 $C L$，双法向核至多 $C K(L)/L^2$，除以分母后丢失 $O_h(1/L)$。两倍微分可先写成 $\theta$ 区间上的等式再对实强度取右导数，(3) 与 (4) 给支配。取 $L\to\infty$，在 $d\ge\delta$ 的标签域连同 $\theta$ 对核取弱星子列，(3) 的右端 $m_L/K(L)$ 趋于 $Q$。远端标准采用上一节宽窗时不变。由 $d^2 K_0(d)\lesssim K(d)$ 与 (4)，删去 $d\le\delta$ 的积分统一由
$$
          C\iint_{d\le\delta}g(d)\,d\mu(x)d\mu(y)
                                  \le C_\mu \delta^{D-\beta}
$$
控制。平滑面源情形取 $D=2$。对区间指示函数测试，得到 (1)。

一般 $\mu$ 用同面非负卷积逼近，卷积测度在所有真实半径有相同的上盖。每个固定参数下 $Q$ 收敛由[低维传递][charge]及对角选列，且 $Q(\mu)\le|\mu|$。离对角可把测度 $N_\theta\,d\theta\,d\mu^{\otimes2}$ 一起取弱极限，有共同上盖
$$
      K_0(d_\theta)\min\{Q(\mu_\theta),C/g(d_\theta)\}
                           \,d\theta\,d\mu^{\otimes2},
$$
因为 $Q(\mu_\theta)$ 沿逼近由 (2) 等度连续。Radon–Nikodym 导数即为所需核。若只给支撑上的运动，可先在每个时刻把速度作空间 Lipschitz 延拓并磨光，用该速度输运初始卷积。具体可逐分量用下确界延拓，得到关于时间连续、空间一致 Lipschitz 的速度；在支撑上原轨道仍是其常微分方程的唯一解。磨光速度在固定紧集上一致逼近，流及标签速度一致收敛，双 Lipschitz 常数由统一速度界给出，故相同传递适用。

(1) 和 (2) 给出对任意薄测度可用的正形变公式。并未说明对背景再加一枚正源以后该速度一定增加，尤其不能从核本身非负推出 $DQ(\mu_\theta)$ 对伸缩单调。

[plane]: ../../20261211-conformal-locality/choice/magnetic/pressure.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[edge]: ../../20261211-conformal-locality/choice/magnetic/planar.md
[arm]: ../../20261211-ising-c4-10-replica-coupling/plane/arm.md
[far]: ../../20261211-ising-c4-10-replica-coupling/plane/charge.md
[open]: ../../20261211-conformal-locality/choice/magnetic/opening.md
[charge]: ../../20261211-tangent-uniqueness/field/cube/measure.md
[hard]: ../../20261211-tangent-uniqueness/field/cube/hausdorff.md
[diff]: ../../20261211-tangent-uniqueness/fk/trace.md
[hit]: ../../20261211-tangent-uniqueness/box/sector.md
