# 零双迹迫使低能态在迹交换子上有无穷相对熵

## 1　结果和输入

固定一枚实际磁切线，假设 $\Theta\ne0$ 且 $G_X\equiv0$。保留以下结果的候选标记和上游条件。

* 02 [有界迹子网](../../20261211-ising-c4-02-entropy/beam/algebra.md)、[全物理动量](../../20261211-ising-c4-02-entropy/beam/shear.md)、[四次方代价 (1)](../../20261211-ising-c4-02-entropy/beam/filtration.md)（结果库 `trace-subnet-modular-tail-fourth-power`）及前次[单应力的光壳测试](../../20261213-single-source-dynamics/work/wave.md)。在偶 Hilbert 空间上写 $N_L$ 为半径 $L$ 的开菱形 $Q_L$ 中的真实迹子网代数，$M_L$ 为全偶代数。真空 $\Omega$ 对 $N_L\subset M_L$ 均循环分离。$F_A$ 表示局域元在正光壳上的首项。
* 前次[时间片 (1)–(2)](../../20261213-single-source-dynamics/work/timeslice.md)与[偶压缩](../../20261213-single-source-dynamics/work/dualdisk.md)及 07 [远端量子互信息](../../20261211-ising-c4-07-radial-comparison/orbit/information.md)（`inner-disk-remote-mutual-information-decay`）。用全网的局域应力从属。无需假设菱形对偶在全部半径成立。

记 $\omega$ 为真空态，$\omega_\xi$ 为单位向量态，定义
$$
                       B_{L,R}= N_L'\cap M_R .
$$

**结论。** 任选固定 $d\ge1$。在任意小的 $Q_1$ 内子菱形可找 $d$ 个偶酉 $U_j$，令 $V=\operatorname{span}\{U_j\Omega\}$，则 $\dim V=d$。设 $t\to\infty$，$1\le L\le t$，$R=Le^{2t}$。存在**同一个投影** $P\in B_{L,R}$ 使
$$
     \omega(P)\le e^{-t/3},\qquad
     \inf_{\xi\in V,\ \|\xi\|=1}\omega_\xi(P)
                   \ge \frac{c_V}{\sqrt{L(L+t)}} .                   \tag{1}
$$
所有这些单位向量态在 $M_L'$ 上受 $C_V\omega$ 支配，其中每个 $U_j\Omega$ 在 $M_L'$ 上与真空完全相同。在 $B_{L,R}$ 上却有
$$
      S(\omega_\xi\Vert\omega)\ge
               \frac{c_V t}{3\sqrt{L(L+t)}}-\log 2.                 \tag{2}
$$
因而固定 $L$ 时，限制到 $N_L'$ 的相对熵为无穷。这里是局域投影实测两点分布的下界，不是对模生成元绝对值的估计。

**低能版。** 可预先指定物理 Hamilton 量 $H$ 的任一开能带 $(a,b)$，$0<a<b<\infty$，将 $V$ 改为该带内的一个固定 $d$ 维空间。任取 $0<\alpha<1$，沿 $L=t^\alpha$，(1)–(2) 保持，而同尺度 $M_L'$ 上任意 $0\le D\le1$ 满足
$$
              \sup_{\xi\in V,\ \|\xi\|=1}\omega_\xi(D)
                  \le C_V\omega(D)+C_{V,k} L^{-k}
                        \qquad(k=1,2,\ldots).                       \tag{3}
$$
因此固定任意 $L_0>0$，连这种物理能谱有紧支、在远域有任意阶幂衰减误差的制备态，在 $N_{L_0}'$ 上也有无穷相对熵。见证投影可与任何预先指定的有限区域中的迹观测量最终严格对易。能带内的构造不声称向量由严格局域酉制备。

## 2　从单腿代价到共同检验

用一个支配引理。设 $\pi_1,\pi_2$ 为同一含幺 $C^*$ 代数的两个表示，$\eta_i$ 实现正泛函 $\phi_i$。若正泛函 $\chi$ 满足 $\phi_2\le\phi_1+\chi$，则存在交织压缩 $D:\mathcal H_1\to\mathcal H_2$，满足
$$
                      \|D\eta_1-\eta_2\|\le \sqrt{\chi(1)} .
$$
这里压缩指范数至多一。取 $\chi$ 的 GNS 向量 $y$。将
$\pi_1(A)\eta_1\oplus\pi_\chi(A)y$ 映到 $\pi_2(A)\eta_2$，由支配知为压缩。在闭循环空间的正交补上补零仍交织。取第一分量的限制即得。

记 $S_L$ 为 $N_L$ 的 Tomita 算子，$\Delta_L=S_L^*S_L$。固定单位向量 $\xi$，令
$$
       \delta=\max_{0\le E\le1,\ E\in N_L'}
                   \{\omega_\xi(E)-K\omega(E)\}.
$$
Jordan 分解说明正部质量为 $\delta$，取正部支撑可达。在 $N_L'$ 上将支配引理用于 $\sqrt K\Omega,\xi$ 及此正部，得 $A\in N_L$，$\|A\|\le\sqrt K$，$\|A\Omega-\xi\|\le\sqrt\delta$。因 $\|S_LA\Omega\|\le\sqrt K$，
$$
       \sqrt\delta\ge
       \|\mathbf1_{\{\log\Delta_L>t\}}\xi\|-e^{-t/2}\sqrt K .        \tag{4}
$$

暂设 $V$ 为任意 $d$ 维空间，每一单位向量均满足
$$
       \|\mathbf1_{\{\log\Delta_L>t\}}\xi\|^2
                      \ge c [L(L+t)]^{-1/2}=:h .                    \tag{5}
$$
取 $K=e^{t/2}$。因 $L\le t$，对充分大 $t$，(4) 给 $\delta\ge h/4$。对 $V$ 上任一密度矩阵 $\rho$，选最大特征值的单位特征向量用此检验，得到
$$
    \max_E\{\operatorname{Tr}(\rho E)- (K/d)\omega(E)\}
                          \ge h/(4d) .
$$
检验集超弱紧凸，密度矩阵集紧凸。极小极大给一个共同 $E\in N_L'$，$0\le E\le1$，使
$$
              \omega(E)\le d/K,\qquad E|_V\ \text{的压缩}
                              \ \ge h I_V/(4d).                    \tag{6}
$$
这一步保留了任意相干叠加的下盖。

## 3　局域化检验

对 $M_L,M_R'$ 的代数张量积取联合表示 $A\otimes B\mapsto AB$ 及乘积表示 $A\otimes B\mapsto A\otimes B$，可先在最大张量积上工作。相应真空态和乘积态的范数差满足
$$
         \|\omega_{\rm joint}-\omega_{\rm prod}\|
                       \le C_\lambda(L/R)^{\lambda/2}               \tag{7}
$$
其中固定 07 允许的某个 $\lambda>1$。事实上全磁面代数和远端交换子有该互信息幂界，量子 Pinsker 给 (7)。取偶部再限制到偶空间不改变这里两态的测试值。具体地，全磁面代数记作 $\mathcal M$，偶部压缩到偶空间忠实，由真空分离知之。交换子也一样。$(\mathcal M^\Gamma)'=\mathcal M'\vee\{\Gamma\}$，取偶压缩后等于 $\mathcal M'$ 的偶部压缩，故 (7) 正好覆盖所需的整个 $M_R'$。此处 $\Gamma$ 为磁翻号。

由支配引理，以两态之差 $\omega_{\rm prod}-\omega_{\rm joint}$ 的正部为补量，有压缩 $D:\mathcal H_+\to\mathcal H_+\otimes\mathcal H_+$ 满足
$$
       D AB=(A\otimes B)D,\qquad
       \|D\Omega-\Omega\otimes\Omega\|
                     \le C_\lambda (L/R)^{\lambda/4}=:\eta .
$$
于是
$$
               J=D^*(E\otimes1)D\in N_L'\cap M_R,\quad 0\le J\le1.
$$
对任意 $A\in M_L$，即使 $E$ 没有任何有界定位，仍有
$$
     \left|\langle A\Omega,(J-E)A\Omega\rangle\right|
                                  \le 2\eta\|A\|^2 .                \tag{8}
$$
特别 $R=Le^{2t}$ 时 $\eta\le C_\lambda e^{-\lambda t/2}$。若 $V$ 的单位向量都可在 $o(h)$ 范数误差内由一致有界的 $A\Omega$ 逼近，则 (6)–(8) 给 $\omega(J)\le C_d e^{-t/2}$ 且在 $V$ 压缩后 $J\ge h I_V/(8d)$。取投影 $P=\mathbf1_{[h/(16d),1]}(J)$，利用 $J\le P+h/(16d)$ 及 $\omega(P)\le16d\omega(J)/h$ 得 (1)。最后只测量 $P$，以两点 Shannon 熵至多 $\log 2$，得到 (2)。

## 4　两类制备

先取支在指定小菱形的实应力窗 $T_{vv}(f)$。按单应力光壳公式，其首项在正光锥为非零常数乘 $b_v^2\widehat f$，$b_v$ 是动量与固定零方向的配对。在所需能带的一个紧锥片上可让它非零。选 $d$ 个足够小且互异的时间平移，支撑仍合格。因不同指数在开频段上线性独立，平移后首项在该片上线性独立。各窗 $T_j$ 换为 $(e^{i\epsilon T_j}-1)/(i\epsilon)$，谱定理给真空两腿收敛，局域首项界保独立性。$F_1=0$，故可固定小 $\epsilon$，取 $U_j=e^{i\epsilon T_j}$。真空分离与首项独立给 $U_j\Omega$ 独立，单位叠加的系数一致有界。其首项在同一紧片有统一正范数下盖，两腿有统一上盖，故 02 四次方代价 (1) 的一致版本给 (5)。在 $M_L'$ 上的支配直接由对易得到。

低能版取 $g\in C_c^\infty((a,b))$ 在上述紧片的能量区间为一，$g(s)=\int q(u)e^{ius}du$。用
$$
         \zeta_j=g(H)U_j\Omega,\qquad
         A_j(L)=\int_{|u|\le L/2}q(u)e^{iuH}U_j e^{-iuH}du .
$$
$L$ 足够大时 $A_j(L)\in M_L$，算子范数一致有界，且
$\|A_j(L)\Omega-\zeta_j\|\le C_k L^{-k}$ 对每个 $k$ 成立。由平移协变及在每个固定 $L$ 内两腿积分，$F_{A_j(L)}$ 在该片收敛于 $F_{U_j}$。对欧氏单位系数 $z\in\mathbb C^d$，$A_z(L)=\sum z_j A_j(L)$ 有共同的锥片下盖和两腿上盖。直接用 02 四次方代价 (1) 于这些局域元得
$$
      \|\mathbf1_{\{\log\Delta_L>t\}} A_z(L)\Omega\|
                                 \ge c [L(L+t)]^{-1/4} .
$$
这里共同常数只用固定零方向正频紧带上的首项范数下盖。该带可预先包含所选紧片的投影并避开零。沿 $L=t^\alpha$，取 $k$ 充分大，截尾误差为右端的小量。故 $\sum z_j\zeta_j$ 不会为零，$\zeta_j$ 线性独立。有限维范数等价给归一化后 (5) 及 (8) 所需逼近。以 $A_z(L)$ 和 $D\in M_L'$ 的对易及同一截尾误差即得 (3)。

## 5　有限指数尝试的方向问题

固定 $L\ge1$。若有条件期望 $\mathcal E:N_L'\to M_L'$ 满足 $\mathcal E(Y)\ge\kappa Y$ 对所有 $Y\ge0$ 成立，$\kappa>0$，则
$$
             (\omega\mathcal E)(P)
                 =\omega_{U_1\Omega}(\mathcal E(P))
                 \ge\kappa\,\omega_{U_1\Omega}(P).
$$
故任何这样的正规期望必有
$$
      S_{B_{L,R}}(\omega\mathcal E\Vert\omega)
                    \gtrsim_{\kappa,L}\sqrt{\log R}
                        \qquad(R\to\infty).
$$
直接从指数上界得到的是 $S(\omega\Vert\omega\mathcal E)\le-\log\kappa$，方向相反。不能据此宣称指数无穷。

另一个直接尝试是用 (7) 反向阻止检验。但 (7) 控制 $M_R'$，检验位于 $M_R$，只与内盘的迹子网对易。因此真正缺少的是对**内盘中迹不可见的额外自由度**的局域估计。比如对一个上述低能空间，若能证明 $B_{t^\alpha,t^\alpha e^{2t}}$ 上相对熵为 $o(t^{(1-\alpha)/2})$，便与低能版矛盾。仅靠满偶网的时间片及两区域互信息衰减还没有得到这一点。本结果未排除零双迹分支，也未证明 C。


## 6　合并成同一可交换读数

(1) 的各次投影一般不对易。仍可让所有上述无穷相对熵同时在一个**固定的交换代数**中发生。

固定 $L_0>0$，选一组局域酉空间（取 $L\ge\max(1,L_0)$ 固定），再选任意可数多组低能空间，例如在趋零的一串能带内各取维数趋无穷的空间，均用 $\alpha=1/2$。编号 $j\ge1$。每组用充分大的整数 $n=t$ 的 (1)，略去有限首段使 $P_{jn}\in N_{L_0}'$。在偶空间上取非负二次型
$$
       q(\xi)=\sum_{j,n}2^{-j}e^{n/4}\|P_{jn}\xi\|^2 .
$$
$q(\Omega)<\infty$，故由对易，定义域含稠密的 $N_{L_0}\Omega$。该型闭，因为以各带权投影为分量到直和的算子闭。对应正自伴算子 $A$ 从属于 $N_{L_0}'$，由型在 $N_{L_0}$ 的酉下不变即知。取 $Z=\log(1+A)$，则
$$
       \omega(e^Z)<\infty,\qquad
       \omega_\xi(Z)=\infty
$$
对每组的全部单位向量同时成立。事实上正型序与对数的算子单调性给
$$
       Z\ge\log(1+2^{-j}e^{n/4}) P_{jn}
$$
（也可对有限部分和用对数后取单调型极限），配 (1) 令 $n\to\infty$ 即得。把 $Z$ 截到任意有限高度，用经典相对熵变分下界再放开高度，得到各态在 $Z$ 的谱代数上相对真空的经典熵无穷。这里的 $Z$ 只从属于固定的迹交换子，未断言有固定的外定位半径。这个构造避免把一列不对易的二值检验误作一次联合测量。

