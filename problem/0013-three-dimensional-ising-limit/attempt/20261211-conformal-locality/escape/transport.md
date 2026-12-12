# 变精度球壳把反向轨道搬至同一径向空间

本页的 $Q$ 是一枚有尺度律的实际切线。记 $\mathcal H_c$ 为[径向谱稿](../../20261211-tangent-uniqueness/shell/spectrum.md)中中心化、翻号偶、立方不变的单位球面空间，$S_L=e^{-LD}$ 为 $Q$ 的径向传递。若
$$
                \dim {\bf1}_{(0,3)}(D)\mathcal H_c=1,               \tag{1}
$$
则对任何实际切线 $X$，以 $P_t$ 表其长度 $e^t$ 的双窗归一律，$b(t)$ 表它到 $Q$ 的[停留稿距离](../choice/beta/residence.md)，有
$$
               b(-T)=O(T^{-3})\quad\Longrightarrow\quad X=Q         \tag{2}
$$
（均换到同一个双窗单位）。(1) 中**不计**能量恰为三的方向，允许它们有任意重数。本页不用 $X$ 的尺度律，也不要求 $Q$ 的三点型或四点型非退化。尚未在实际模型证明 (1)。

证明的关键是把每一步带小误差的非齐次传递放到 $Q$ 的同一 Hilbert 空间。加噪报告本身不假设 Markov 性。下文采用[热消去 (1)–(2)](heat.md)、[报告估计 (2)](bootstrap.md)和[球壳报告稿](../choice/spectrum/ring.md)的候选推导。

## 壳与两套概率律

令 $L=4,\ B=e^L,\ t_j=jL,\ r_j=e^{t_j}$，下标 $j$ 为绝对值充分大的负整数。取 $K_j$ 为不超过 $|j|^{1/8}$ 的最大二幂，$A=\{1<|x|<e\}$。在半径 $r_j$ 的壳 $r_j A$ 上读
$$
           Y_j=N_j+K_j^{3/2-\Delta_Q} P_{t_j}|_A .
$$
这里 $P_{t_j}$ 在同一场 $X$ 上按长度和单位换元得到，各 $N_j$ 为独立白噪声。用同一做法从 $Q$ 生成比较报告，记单壳和相邻两壳的律分别为 $\pi_j^X,\pi_{j,j+1}^X$ 和 $\pi_j^Q,\pi_{j,j+1}^Q$。则
$$
           \operatorname{Hell}(\pi_{j,j+1}^X,\pi_{j,j+1}^Q)
                         \le C |j|^{-5/4}.                         \tag{3}
$$
确实，在包住 $A\cup B A$ 的固定大盒用报告长度 $h=c/K_j$，$c>0$ 充分小，[报告估计 (2)](bootstrap.md) 的右端至多 $C|j|^{-3} K_j^3(1+\log K_j)^{32}$。两个壳分别等距换元再独立退化，退化参数均在 $(0,1)$ 的固定紧集。第一壳参数两律相同，第二壳因重新用双窗定标而相差 $O(|j|^{-3})$，这是将固定 $L$ 分成四步、使用 $\rho$ 的乘积式及 (2) 左端。先作相同退化，再用[相邻壳调整增益 (5)](../choice/spectrum/residual.md)于 $Q$，后者对总变差的代价至多 $C|j|^{-3}(1+K_j^{3/2})$。该调整只改变一端，另一端的报告也可进入有界测试。以上两项合计的总变差至多 $C |j|^{-5/2}$，故得 (3)。这里用的增益估计对单条模型的报告成立。

此外，对 $X$ 的任意内端 $F$ 和外端 $G$，分别仅读 $|x|<2r_{j-1}$ 及 $|x|>r_{j+1}$，有
$$
       |E_X\operatorname{Cov}(F,G\mid Y_j)|
                       \le C_N K_j^{-N} E_X|F| E_X|G|              \tag{4}
$$
对每个固定 $N$ 成立。用[球壳报告 (3)](../choice/spectrum/ring.md)的证明即可。该步只要求小长度 $K_j^{-1}$ 上的实际磁单位与 $K_j^{\Delta_Q}$ 可比。相对单位是 $\rho_{t_j}(-\log K_j)$，将对数长度拆成至多 $1+\log K_j$ 步，用 (2) 左端可见其趋于一。故每个 $j$ 可在本条实际切线的原格逼近上用同一屏蔽界再传递到场，常数与 $j$ 无关。两端均有正缓冲，外端可独立加噪。

## 两壳条件算子

令 $T^X_j$ 把 $j+1$ 壳的读数条件到 $j$ 壳。令 $U_j^X$ 把 $L^2(\pi_j^X)$ 中的读数乘上相对白噪声的密度平方根，等距搬到 $L^2(\Gamma_A)$，对 $Q$ 也如此。每个固定强度的密度严格正。记
$$
               \widehat T_j^X=U_j^X T_j^X (U_{j+1}^X)^{-1}.
$$
在共同白噪声空间有
$$
          \|\widehat T_j^X-\widehat T_j^Q\|_{\rm HS}
                                     \le C |j|^{-5/4}.              \tag{5}
$$
事实上，记两壳联合密度为 $p$，边际密度乘积为 $m$，则上述算子的核正是 $p/\sqrt m$。由[固定正距比较](../../20261211-tangent-uniqueness/box/posterior.md)，$p\le C m$。在凸锥 $0\le u\le\sqrt C v$ 上，$u^2/v$ 对 $(u,v)$ 一致 Lipschitz，原点取零。代入 $(\sqrt p,\sqrt m)$，用联合 Hellinger 界及其边际界得到 (5)。

在 $Q$ 的径向空间 $\mathcal H$ 中，用[球壳稿 (2)](../choice/spectrum/ring.md)的分解
$$
     \widehat T_j^Q=A_j B_{j+1},\quad
     A_j=U_j^Q J_{r,K_j}^* S_{(L-1)/2},\quad
     B_j=S_{(L-1)/2}J_{l,K_j}(U_j^Q)^{-1}.
$$
这里 $J_{r,K},J_{l,K}$ 的下标 $r,l$ 分别指本壳外、内球面。相邻两端的强度可以不同，分解只用夹在两壳之间的径向传递。单壳矩阵乘积仍满足
$$
       \|A_j\|,\|B_j\|\le1,\qquad
       \|B_j A_j-S_L\|\le C_N K_j^{-N}.                             \tag{6}
$$
以上在含真空的空间上使用，稍后再排除真空。

## 点迹的序列

写 $W_j=W_{r_j},\ w_j=w_{r_j}$，采用[热消去稿](heat.md)的记号。置
$$
        u_j=U_j^X E_X[W_j\mid Y_j],\qquad
        v_j=A_j^*u_j\in\mathcal H,\qquad
        \epsilon_j=|j|^{-5/4}.
$$
有 $\|v_j\|\le\|u_j\|\le w_j$，且 $w_{j+1}\le B^3 w_j$。这些向量在各自空间中均翻号偶、立方不变，由测量和单位换算的对称性。对 $G$ 仅读 $r_{j+1}$ 外的资料，在 (4) 用 $F=W_{j-1}$，则
$$
 \left|E[W_{j+1}G]
      -B^3 E\big[E[W_j\mid Y_j]\,G\big]\right|
                       \le C_N K_j^{-N} w_{j-1} E|G| .              \tag{7}
$$
用到 (1) 型传播律 $E[W_{j-1}\mid Y_j]=B^{-3}E[W_j\mid Y_j]$，且 $W_{j-1}$ 只读半径 $r_{j-1}$ 外任意薄的壳。取 $G$ 为二次单位球或下一壳的带噪报告测试，依次得到
$$
     w_{j+1}\le B^3\|u_j\|+C_N K_j^{-N}w_{j-1},\qquad
     \|u_{j+1}-B^3(\widehat T_j^X)^*u_j\|
                            \le C_N K_j^{-N}w_{j-1}.
$$
在 (5)–(6) 中取充分大的固定 $N$，故
$$
 \begin{aligned}
       \|u_{j+1}-B^3 B_{j+1}^* v_j\|&\le C\epsilon_j w_{j-1},\\
       \|v_{j+1}-B^3 S_L v_j\|&\le C\epsilon_j w_{j-1},\\
                      w_{j+2}&\le C\big(\|v_j\|+\epsilon_j w_{j-1}\big).
                                                                    \tag{8}
 \end{aligned}
$$
特别地，(8) 的误差是相对于前一份迹范数的上盖。

## 热方向与边际方向

设 $\Pi$ 为 $\mathcal H$ 中翻号偶、立方不变、能量至多 $\lambda_1$ 的正交投影，包含真空。则
$$
                 \|\Pi v_j\|=o(w_{j-1})\qquad(j\to-\infty).          \tag{9}
$$
若某个 $w_j=0$，由 (1) 型传播以后恒零，可直接用下段末尾的判据。否则固定 $m\ge1$，用 (8) 和 $w_{k+1}\le B^3 w_k$ 连乘有限步。因 $B^3 S_L$ 在 $\Pi$ 空间的最小倍率为 $B^{3-\lambda_1}$，得到
$$
      B^{m(3-\lambda_1)}\|\Pi v_j\|
                    \le w_{j+m}+O_m(\epsilon_j w_{j-1}).
$$
由 $b(-T)\to0$ 及所有固定倍率的 $\rho\to1$，有 $P_t\to Q$，可先缩固定大盒进入 $U$ 再去噪，如[停留稿](../choice/beta/residence.md)。对 $w_{j-1}$ 用[热消去 (2)](heat.md)，$a=B^{m+1}$，先送 $j\to-\infty$。所得 $\limsup_j\|\Pi v_j\|/w_{j-1}$ 至多 $C_Q B^{-m\gamma}$，再送 $m\to\infty$ 得 (9)。

按 (1)，余下对称空间上的 $B^3 S_L$ 范数至多一，能量三处可恰为一。记 $M_J=\sup_{k\le J}w_k$。因[热消去 (2)](heat.md)给 $w_k\to0$，从负无穷向前累加 (8) 的第二式，在 $j\le J$ 得
$$
      \|(1-\Pi)v_j\|\le C M_J \sum_{k\le J}\epsilon_k=o(M_J)
                                       \qquad (J\to-\infty).
$$
和 (9) 合并，在 (8) 第三式取 $j\le J-2$ 的上确界，有 $M_J\le o(1)M_J$。故某个充分早的 $J$ 已有 $M_J=0$。球外点迹代表为零使任意充分远的分离点迹二点为零，可先对远处的光滑迹窗用[有界壳代表](../stress/separated.md)再取点极限。由[分离迹判据](../stress/trace.md)得 $X$ 尺度协变，因 $P_t\to Q$ 得 (2)。
