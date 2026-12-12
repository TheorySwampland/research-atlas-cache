# 真空旁观与实验室角

Lacia，t16x。题定实际切线 $X_i\to X$。采用 07 [能量紧空间][leak]、[局部正规及提升][local]、[整光线的角平均公式 (2)][angle]、[应力逼近][affiliation]以及 t16w [局域纵荷][boost]、[张量和 (1)–(4)][sum] 的候选输入。沿用 $2ab=M^2+k^2$，$Q=b(Y^2+\Lambda^2)$，$G=bY$，$H_g=b\mu(g(Y+x))$。$b$ 是纵动量，$M$ 为内部质量，$Y=i\partial_k$，$J_{\rm lab}$ 为空间转动生成元。角频投影始终指**在原列先投影**。

## 一轴的结论

在能量紧超积 $\mathcal L$ 中，$\mathcal P$ 表固定轴 $Q$ 谱紧的部分，$\mathcal S_0=\ker b^0$，其中 $b^0$ 是局域纵动量。由 t16w 局域纵荷，在真空中心部分 $\mathcal H_X\otimes\mathcal S_0$ 中，$\mathcal S_0$ 代表物理腿恰为真空，旁观腿可以非真空。写 $P_l=[\mathbf1_{J_{\rm lab}=l}]$。有
$$
  \boxed{\qquad
      P_l(\mathcal P\cap\mathcal S_0\cap\{b>0\})=0
                         \qquad(l\in\mathbb Z).
        \qquad}                                                     \tag{1}
$$
这里 $\{b>0\}$ 表超积上**总**纵动量严格正的谱空间。只用一轴的 $Q$ 谱紧性，不需其它角的矩。更一般地，只须 $H_{g_R}\xi\to b\xi$ 在每个有界 $b$ 带内成立，$0\le g_R\le1$ 是趋于一的紧横窗。

### 角投影保持物理真空腿

$\mathcal S_0$ 正是局域网读数为真空态倍数的向量空间。正向由局域纵荷稿，反向因这类向量的循环表示为真空表示，在重数放大中只能是 $\Omega_X$ 张量一枚向量，使用真空表示不可约。特别两槽都在 $\mathcal S_0$ 时，任一局域元的矩阵元等于真空期望乘以两槽内积。它约化物理平移。

对任意一列转角 $\theta_i$，$[U_i(\theta_i)]$ 保持 $\mathcal S_0$。确实按超滤取角极限 $\theta$，由 07 局部正规稿的共同提升，旋转提升后的局域元仍是共同有界支撑、保能量紧性及其伴随的列。在强收敛副本上它给相应的角 $\theta$ 旋转，故在整个空间上也由提升唯一性给出同一共轭。变角在强副本上可用共同柱表和旋转的连续性，也见[推进极限 (1) 的变方向证明](../mellin/ray.md)。于是向量的真空态性质保持。

取单位向量 $\xi\in\mathcal S_0$ 的代表列。对每枚局域元 $C$ 的提升 $C_i$，有
$$
 \lim_\omega\ \sup_{\theta,\phi}
 \left|\left\langle U_i(\theta)\xi_i,
      (C_i-\omega_{\Omega_X}(C))U_i(\phi)\xi_i\right\rangle\right|=0 .
$$
若否，逐项选两枚角度与前段矛盾。先在原列对两个角分别作 Fourier 积分，得 $P_l\xi\in\mathcal S_0$。这一步避免把原列角积分直接等同于超积强连续群的积分。

### 固定角的真空读数

取 $\eta=P_l\eta\in\mathcal S_0$，先限在共同物理能带，代表也可取在相同实验室角和稍宽的共同能带。则
$$
                         H_{n,g}\eta=0
                  \qquad(g\in C_0(\mathbb R))
                                                                    \tag{2}
$$
对每个角度 $n$ 成立。证明先取 Fourier 支光滑紧含于非零横频的实 Schwartz 窗。原列的
$$
       \langle\eta_i,e^{iu a_{n,i}} H_{n,g,i}
                            e^{-iu a_{n,i}}\eta_i\rangle
$$
与角度无关，因为旋转只使输入多一枚标量相位。以光滑短弧概率窗和实 Schwartz 的 $u$ 窗平均，后者 Fourier 光滑紧支。由 07 角平均公式，这是类空紧转移的 Schwartz 应力读数。其在 $\eta$ 上为真空值，故为零。

说明这里的真空比较。对该固定应力窗，按 07 应力逼近稿第三步，在共同有界能带的像范数上同时逼近输入 $\eta_i,\Omega_i$，先截时空支撑，再截算子及伴随，最后作固定小时间磨光。每个近似都是有共同有界定位、保能量紧性的一致有界列，由 07 局部正规稿在 $\mathcal L$ 上是某个局域元。故两份读数只差 $\|\eta\|^2$ 的因子，逐层撤近似仍成立。真空值也可直接用 $H_{n,g,i}\Omega_i=0$。并未要求不带角平均的荷本身从属于局域代数。

让 $u$ 窗趋近似单位，由共同能带和 $\|H_{n,g}\|\le B\|g\|_\infty$ 于 $b_n\le B$ 有一致标量误差。故 $\langle\eta,H_{n,g}\eta\rangle=0$。去横频限制用一致范数逼近，低频小段只付 Fourier 一次范数。非负 $g$ 用荷正性得 (2)，再线性组合。

### 去横窗

取 $\xi\in\mathcal P\cap\mathcal S_0$，限于总 $b$ 的正紧段。$b^{-1}\xi$ 仍在这两份空间里，因为 $b$ 与 $Q$ 强对易。取 $0\le g_R\le1$ 在 $[-R,R]$ 为一的连续紧横窗。在 $Q\le T$ 内，$0\le b-H_{g_R}\le T/R^2$，有界 $b$ 带用 $Q$ 紧性撤去 $T$。故对上段任意 $\eta$ 有
$$
   \langle\eta,\xi\rangle
            =\lim_{R\to\infty}\langle H_{g_R}\eta,b^{-1}\xi\rangle=0.
$$
可取 $\eta$ 为 $P_l\xi$ 的物理能量截断，因能量和转角对易，且这两份截断都保 $\mathcal S_0$。于是 $P_l\xi=0$。穷尽总 $b$ 的正紧段得 (1)。这一结论不要求 $P_l$ 与 $Q$ 或 $b$ 对易。

## 远参考单磁的剩余投影

再用[共同带及局部弱极限 (3)–(6)](vacant.md)的最小磁权与无穷多阶全一假设。取 t16w 张量和稿 (4) 的逐列归一 $W_i(X)$，原远参考波记为 $u_i$，可在 $W_i^2$ 中另加 $\|(1+\Lambda)^{-u}u_{i,X}\|^2$，$\delta<u<1/2$，再按该稿末段加入固定可数列 $s_a\downarrow\delta$ 的 $\|M^{s_a} u_{i,X}\|$ 误差，使 $u_{i,X_i}/W_i(X_i)$ 满足本端局部弱极限 (3)。加入后仍有 $\sup_i\int W_i^2d\pi<\infty$。取固定外波 $\psi\in L^2(db\,dk/b)$ 与固定连续紧支 $f$，令
$$
       \xi=\left[\,\psi\otimes
            \frac{ f(\Lambda_i)u_{i,X_i}}{W_i(X_i)}\,\right].
$$
先在 $b$ 正紧段且 $Y$ 有界的外波上用张量和稿 (4)，再取普通范数闭包。$\xi\in\mathcal P$，总 $b>0$。记真空中心支撑为 $Z_{\rm vac}$，则
$$
  \boxed{\quad
      Z_{\rm vac}\xi\in\mathcal S_0,\qquad
       P_l Z_{\rm vac}\xi=Z_{\rm vac}P_l\xi=0
                            \qquad(l\in\mathbb Z).
       \quad}                                                       \tag{3}
$$
第一式因为两腿均非真空的部分由张量和稿 (4) 消去，旁观腿为原精确真空的部分由本端局部弱极限 (4) 消去，留下物理真空腿。$Z_{\rm vac}$、总平移及 $Q$ 的相容性用张量和稿 (1)。再由 (1) 得 $P_l Z_{\rm vac}\xi=0$。为换序，$Z_{\rm vac}$ 是 $\mathcal S_0$ 的局域循环张成投影，故任一变角列均保持它的像及其正交补，逐项反选角度后积分给与 $P_l$ 对易。

在质量上端紧的内部超积中记 $P_{\rm int}$ 为各共同有界 $|M_iS_i|$ 谱段所张成空间的投影，$P_{\rm rot}=\sum_{l\in\mathbb Z}P_l$。若写 $\xi=\psi\otimes h$ 如上，则
$$
  \boxed{\qquad
      P_{\rm rot}\xi=\psi\otimes P_{\rm int} h,\qquad
               Z_{\rm vac}(\psi\otimes P_{\rm int}h)=0 .
          \qquad}                                                   \tag{4}
$$
首式对任何普通外波和质量上端紧的内部波都成立。这里内波的质量谱紧性对 $f$ 等于零附近常数的光滑窗直接由张量和稿归一及角图传播得到，也可由 $\xi\in\mathcal L$ 及 $M\le D_{\rm phys}$ 得到，$D_{\rm phys}$ 是物理能量。一般连续紧支窗用普通范数逼近。注意 (4) 没有把极限投影换成一个固定锐端点的原列投影。

确实先限 $M_i\le D$，且 $\psi$ 光滑紧支在 $b>0$。按 07 [窄角平均 (5)][low] 或 t16w [两向预算 (4)][budget] 的同一换轴计算，对任意充分小 $\epsilon>0$ 在原列作角宽 $\epsilon$ 的光滑概率平均。在 $|M_i S_i|\le L$ 上，向量改动至多 $C_{D,\psi}(1+L)\epsilon$ 乘内波范数。余部在同一标架中有 $e^{iM_i S_i\phi(\theta)}$ 的相位，$\phi'$ 在所用紧片模有正下盖，$\phi''$ 有共同上盖。具体由 $2(1-\cos(M\phi))=M^2(1-\cos\theta)/(b b')$ 在小角取带号的反正弦，$b'$ 为逆换元处的纵动量。其余外窗的普通范数和一阶导一致有界。固定 $\epsilon$ 后分部一次，平均的范数至多 $C_{D,\psi,\epsilon}/L$ 乘内波范数。于是取超极限后，此平均消去 $1-P_{\rm int}$ 部分，令 $\epsilon\downarrow0$ 后在 $P_{\rm int}$ 部分趋恒等。另一方面每个固定宽度的角平均可在算子范数中用有限角频投影的线性组合逼近，宽度趋零就强趋 $P_{\rm rot}$。遂得首式，撤质量上端及外波限制用普通范数。次式由 (3) 直接给出。

所以若 $P_{\rm int} h$ 仍有非零部分，它在所有普通外波下均给出与真空全局不相交的局部正规向量。还未排除这样的扇区，也没有通过 (1) 排除旁观腿中角频趋于无穷的部分。

[low]: ../../20261211-ising-c4-07-radial-comparison/commutator/low.md
[budget]: ../../20261211-conformal-locality/marginal/budget.md
[leak]: ../../20261211-ising-c4-07-radial-comparison/massless/leak.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[affiliation]: ../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md
[boost]: ../../20261211-conformal-locality/midpoint/boost.md
[sum]: ../../20261211-conformal-locality/disk/sum.md
