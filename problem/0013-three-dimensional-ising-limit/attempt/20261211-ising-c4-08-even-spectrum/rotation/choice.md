# 失效列可以只用真实磁质量窗

Lacia，ising-c2-08。取[单点纵位置 (1)–(4)](station.md)和[移动截断 (1)–(6)](transition.md)的题定三维临界模型、能量紧序列表示及所列候选前提。采用 06 [短长度 (1)][short]、12 [降阶 (1)、(8)–(17)][ladder]、t16x [单向极限 (1)][ray]、t16w [真二次剖面的张量和 (1)–(3)][sum]。在此还保留后两项对变化切线及强比较的上游要求。以下不假定磁权或全一。

## 只改动远处的代表

写 $U_{r,j}$ 为翻号奇、正质量、$\Lambda\le r$ 且 $|S|\le j$ 的闭空间，$P_{r,j}$ 为其正交投影，$z_{r,j}$ 为 06 低质量系数的 Riesz 代表。沿用 $h_X(t)^2=K_X(1/t)/t$。所要讨论的是
$$
             \sup_{X,r,j} h_X(1/r)\|z_{r,j}\|<\infty .             \tag{1}
$$
这里仅把系数的上盖改成一致常数，未要求其余项也一致。

预先任取非负偶 Schwartz 函数 $\phi$，$\phi(0)=1$。特别可以取余弦原像支在 $[-1,1]$ 的一枚，例如两份半宽窗的 Fourier 变换之积。亦可以取 $\phi(x)=e^{-x^2}$。令
$$
       c_R=\int\phi(Rm)d\rho_X(m),\qquad
           v_R=J[\phi(Rm)]/c_R .
$$
则 $c_R\asymp h_X(1/R)^2$，对每个 $k\ge0$，
$$
 \boxed{\begin{aligned}
     \|(1+RM)^k v_R\|&\le C_{k,\phi}/h_X(1/R),\\
      \|P_{r,j}v_R-z_{r,j}\|
             &\le C_{\phi,j}(r/R)^\eta/h_X(1/r)
                                    \qquad(R\ge2r).
 \end{aligned}}                                                      \tag{2}
$$
首行按 $M\le1/R$ 及其后二幂求和，用磁质量累计与严格滑动幂。次行同 12 (8) 的测试法，任取 $U_{r,j}$ 的单位波 $w$，在 $M\le1/R$ 和直至 $1/r$ 的各二幂带上对 $w-\langle z_{r,j},w\rangle\Phi$ 用 06 (1)，在其后用普通范数及累计界。各档的 $\phi$ 快降支付 $\eta$ 和两份磁幂，且 $\langle v_R,\Phi\rangle=1$，即得。每次固定 $j$，$\Phi=J1$ 仅按带配对。时间支紧时另有 $\Lambda\le R$，Gaussian 版本没有这一步。

由 (2)，若 (1) 失败，则
$$
        \sup_{X,r} h_X(1/r)
             \liminf_{R\to\infty}\|\mathbf1_{\Lambda\le r}v_R\|
                          =\infty .                                \tag{3}
$$
例如沿用 12 的选列，先取 $X_i,r_i,R_i$ 使 $h_{X_i}(1/r_i)\|\mathbf1_{\Lambda_i\le r_i}v_{R_i}\|\to\infty$，再在 $s_i\ge r_i$ 取该读数在右侧半轴上上确界的一半以上。置
$$
        \xi_i=v_{R_i}/\|\mathbf1_{\Lambda_i\le s_i}v_{R_i}\| .
$$
则 12 (10)–(17) 对此列原样成立，因选列后的计算只需 (2)、$S v_R=0$ 及该稿所列上游。特别改用 $s_i$ 长度单位后 $R_i/s_i\to\infty$，有 $M_i^\sigma\xi_i\to0$ 对每个 $\sigma\ge\delta_+$ 成立，$M_i$ 指新单位。按物理磁谱的换元，$\xi_i$ 在这份单位中仍是**真实单磁列** $J_i[\phi((R_i/s_i)m)]$ 乘正实数。

这使 (3) 特别可以和 t16w [真长度小窗 (1)–(2)](../../20261211-conformal-locality/horizon/confined.md) 的同一 Gaussian 波比较。一致临界上盖若只在这一个磁窗、每条 $X$ 的任意一条合适无穷列取得，就足以证 (1)。这里的常数须对 $X,r$ 一致，所选无穷列可依赖二者。

## 局部弱极限

在新单位取子列使实际切线趋于一枚 $X$。对固定外波 $\psi$ 和紧支连续长度窗 $F$，
$$
     \boxed{\qquad \psi\otimes F(\Lambda_i)\xi_i
                        \ \rightharpoonup\ 0
                       \quad\text{对一切强收敛测试} .\qquad}       \tag{4}
$$
这是 t16x [局部弱零 (4)][vacant]的同一末步，此处用 12 (13) 替换依赖极小磁权的该稿 (1)。先把外波取在固定 $b$ 正紧段，长度支撑在 $[0,L]$。给强收敛测试 $y_i$，先将 $F$ 移到该槽。$y'_i=\bar F(\Lambda_i)y_i$ 去真空后仍强收敛。理由是用 $b,bY,Q$ 的联合谱先在 $b$ 离零的紧段按 $\Lambda^2=Q/b-Y^2$ 截取，然后穷尽，见[单向极限][ray]的强比较及[局部弱零稿][vacant]。在与 $\psi\otimes\xi_i$ 配对时，可把 $y'_i$ 在 $Q\le T$ 截断，误差上盖为
$$
                   C_L\|\psi\|\,\|\mathbf1_{Q>T}y'_i\|,
$$
因 $Q$ 的谱演算保持真长度支撑。该尾在 $T\to\infty$ 一致小。固定 $T$ 后，取共同光荷 $P_i$，以
$\mathbf1_{P_i(s)\le T}y'_i$ 逼近 $\mathbf1_{Q\le T}y'_i$，其中 $P_i(s)=e^{-s}U_sP_i U_s^*$。依 [单向极限 (1)][ray]，先对 $i$ 取上极限，再令 $s\to\infty$，误差趋零。两者均在 $Q\le T$，故配对误差只多付与 $s$ 无关的常数，见[移动截断 (4)](transition.md#光轴截断的上盖及中间选择)。每个固定 $s,T$ 的配对由 12 (13) 趋零，因为 $P_i(s)\le T$ 的谱空间包含在 $P_i\le e^{2s}T$ 内。此处的外波可先取光滑，按紧 $b$ 段的 $Q$ 上盖撤去近似。一般外波在 (4) 用 $F(\Lambda_i)\xi_i$ 的一致普通范数即可。

## 真空中心的剩余项

取 $\psi$ 的 $b$ 支在正紧段、$Y$ 支在紧段，先取光滑。在 t16w [张量和][sum] 的真空中心子空间中，物理腿和旁观腿同时非真空的投影消去
$$
                  w=[\psi\otimes F(\Lambda_i)\xi_i].
$$
确实对任意足够大 $T$，这一列可以写成共同有界乘子 $F(\Lambda_i)$ 作用于 $\psi\otimes f(\Lambda_i/T)\xi_i$，$f$ 取[单点稿 (2)](station.md#局部向量)的窗。可再乘固定的 $Q$ 低谱截断，因为外窗与 $F$ 的支撑固定。未乘 $F$ 的普通范数、质量图上盖分别为 $C_\psi T^{\delta_+}$ 和 $C_\psi T^{\delta_+-1}$。这些正是[张量和 (3)][sum]的两份输入。故随 $T\to\infty$，双非真空部分消失。再用 (4) 除去原强副本，放宽外波的支撑条件用稠密性。于是
$$
        \boxed{\qquad
           Z_{\rm vac}w\in J_{\rm vac}
                       (\mathbb C\Omega_X\otimes\mathcal S) .
           \qquad}                                                  \tag{5}
$$
$J_{\rm vac}$ 是张量和稿中的等距，与单磁列 $J$ 分开。$\mathcal S$ 表该稿的旁观空间。对原强副本以外的纯旁观以及全局不相交的余项尚未排除。不能把 (4) 直接升级为超积内普通零向量。取 $F$ 在 $[0,1]$ 取一时，(1) 的失效反而要求至少一份这样的非零余项。

[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[sum]: ../../20261211-conformal-locality/disk/sum.md
[ray]: ../../20261211-ising-kac-fold/mellin/ray.md
[vacant]: ../../20261211-ising-kac-fold/generator/vacant.md
