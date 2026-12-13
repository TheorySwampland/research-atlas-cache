# 只用小尺度包络的双迹系数及零谱轨道

Lacia。沿用[固定点附近的双迹剪切 (2)、(5)、(6)](near.md)及其候选前提。特别用 03 [内部紧性 (1)–(2)][internal]、[共同强列][common]，02 [迹谱式 (1) 后][mixed]、[正长度式 (1)][zero]及[双迹表 (1)–(4)][table]。伸缩 $\sigma_t$ 将长度单位换成 $e^t$。在题定模型实际切线紧集上，令 $a(X)=\sqrt{b(X)}$，其中 $b(X)$ 为单位距离迹二点。取 $0<\delta<\min(2\alpha-1,1/2)$，$\alpha$ 是严格体磁下幂。记
$$
      W(X)=\sup_{s\ge0}e^{-\delta s}a(\sigma_{-s}X),\qquad
      D_X(r)=\int_0^1 A_X^\Theta(r,w)\,dw .
$$
$W$ 连续，因为尾项一致小。这里 $W$ 不用较大尺度的值。

## 结论

每个固定 $K\ge1$ 都有 $\epsilon_K,c_K,C_K>0$ 使
$$
 \boxed{\quad 0<a(X)\le\epsilon_K,\quad W(X)\le K a(X)
      \quad\Longrightarrow\quad
          c_K b(X)\le D_X(1)\le C_K b(X) .\quad}                    \tag{1}
$$
此外 $|D_X(1)|\le C W(X)^2$ 对全体切线成立。设 $m$ 为伸缩不变正测度，$\int b\,dm<\infty$，且几乎处处 $G_X\equiv0$，$G$ 取 02 双迹表。则存在**不依赖测度**的 $\epsilon_*>0$ 使
$$
 \boxed{\quad
       \text{对几乎处处的 }X,\qquad
       b(X)=0\quad\text{或}\quad
       \inf_{t\in\mathbb R} b(\sigma_t X)\ge\epsilon_* .
       \quad}                                                       \tag{2}
$$
特别若 02 [迹对正谱 (1)][trace] 取等且 $\int b\,dm=1$，限制到非固定集后测度有限，可换为远离全部固定点的紧不变集上的不变概率。这里尚未证明平均取等。

## 改用物理迹腿

设 $X_i\to X$，$0<a_i=a(X_i)\to0$，$W_i=W(X_i)\le K a_i$。目标只需要物理标量的极限。对偶 Schwartz 窗 $\chi$，取
$$
         w_i(\chi)=a_i^{-1}J_{\ell,i}[M^2\chi],\qquad
         d\nu_i=M^4\,d\rho_{\ell,i}/a_i^2 .
$$
02 迹谱式直接给
$$
      \int e^{-M}d\nu_i=4\pi,\qquad
      \nu_i([0,L])\le C K^2(1+L)^{5+2\delta}.                       \tag{3}
$$
低端 $L\le1$ 用第一式，大端用半径 $1/L$ 的二点或逐二幂带。没有给 $M^{-4}d\nu_i$ 的低端上盖。

若 $\widehat\chi$ 支在 $[-l,l]$，$w_i(\chi)$ 支在 $\Lambda_i\le l$，因 $M^2\chi$ 在零取值为零。它们的质量大端由 (3) 一致紧，又全在静止自旋零。按 03 内部紧性，$w_i(\chi)$ 预紧。特别在这里不会有范数逃到零质量。为写清这点，固定一枚这样的实窗 $\chi_0$，$\chi_0(0)=1$。若有 $\epsilon_i\to0$ 使 $\nu_i([0,\epsilon_i])$ 沿子列有正下盖，则在该列抽出 $w_i(\chi_0)$ 的内部强极限。用质量连续平台先截 $[0,h]$，再令 $h\to0$，极限上有正的零质量份额。这与内部空间只含正质量矛盾。

由偶 Schwartz 拓扑的 Fourier 截断和 (3)，可取共同子列，使 $w_i(\chi)$ 在全部上述窗上强收敛，极限 $w(\chi)$ 与质量乘子交织。$\nu_i$ 在紧段上弱收敛于其谱 $\nu$，保留 (3) 第一式，使用大端指数和刚证的无零端损失。实性、翻号、静止角及真长度支撑按共同强列稿传递。因此 $w$ 是增长阶 $5/2+\delta$ 的内部标量点源。外部乘上单位标量后，普通能量 $\le L$ 累计范数为 $O_K((1+L)^{3+\delta})$。所有这些界对 $a_i$ 换成 $W_i$ 都以 $K=1$ 成立，只有 (3) 第一式改为 $\le4\pi$。
## 只用半径不超过一的壳

按[固定点稿 (4)–(5)](near.md)，02 壳恢复给归一化后的 $O_i=\Theta_i^E/a_i$ 及其极限 $O$ 在 $0<r\le1$ 的壳上界 $C_K r^{-3-\delta}$。这已经够传递 (5)。具体只对两个固定小球用这个界，大半径处的应力是未归一化的应力。两边热波的大端由 (3) 及热因子，低端由 $\nu_i$ 的一致紧性。把分母取为 $W_i$ 时，直接用球谐外传对固定单位配置的系数上盖，给所有 $X$ 的 $|D_X(1)|\le C W(X)^2$。若 $W=0$，原迹为零，结论也成立。

在固定点 $X$ 上，$O$ 仍有单位距离二点一。只用 $0<r\le1$ 的球面分解，所得向量可能有能级
$$
                           0<h\le 3+\delta .                        \tag{4}
$$
能级零只有常数，按中心化消失。相容式 $v(r)=S_{\log(r/s)}v(s)$ 在任意 $r>s>0$ 成立，故有限份量的分解也延至所有正半径。初级性只需 $h-1<1+2\Delta$，上端已足够。按固定点稿 (5)–(6)，平移 Ward 给
$$
         \lim_i D_{X_i}(1)/b_i
           =\frac{3}{8\pi C_T(X)}\sum_h h c_h>0,\qquad
        c_h\ge0,\quad\sum_h c_h=1 .
$$
这证明 (1)。同一子列对每个固定 $r>0$ 还给
$$
    \lim_i D_{X_i}(r)/b_i
       =\frac{3}{8\pi C_T(X)}\sum_h h c_h r^{1-2h}.                 \tag{5}
$$
确实改用相距 $r$ 的内端两点和趋远应力时，外传给 $r^2D_{X_i}(r)$ 的比值，Ward 给 $r^{3-2h}$。用每个 $r$ 的固定小壳及共同的 $w$ 即可，无需按 $r$ 重新挑选不同的极限标量。

## 排除小值回归

若 $G_X\equiv0$，02 双迹表 (2) 给 $D_X(r)=0$ 对全部 $r>0$，用七维变换唯一性及 $O(r^{-5})$ 大端。于是 $D_{\sigma_t X}(1)=0$ 对全部 $t$。取 $\epsilon=\epsilon_1$ 如 (1)。若 $0<W(X)<\epsilon$，则
$$
                    W(\sigma_t X)=e^{-\delta t}W(X)
                                 \qquad(t\ge0).                     \tag{6}
$$
事实上记 $f(t)=e^{\delta t}a(\sigma_t X)$，则 $e^{\delta t}W(\sigma_t X)=\max_{s\le t}f(s)$。若右边曾增大，先取严格介于 $W(X)$ 与 $\epsilon$ 且低于这一新值的门槛。首次达到门槛处 $a=W\in(0,\epsilon)$，与 (1) 冲突。这里没有假设 $a$ 可微。

最后 $\int W^2dm\le C_\delta\int b\,dm$。确实正距离迹二点为递减函数，故 $0\le t\le1$ 时 $b(\sigma_t Y)\le e^6 b(Y)$。将上确界按单位区间切开后用平方和及不变性。于是 $\min(W,\epsilon)^2$ 是可积函数，按 (6) 在正时间不增，在 $0<W<\epsilon$ 时严格下降。由不变性该开带为零测集。对所有有理时刻同取满测集，再由连续性，任一剩余轨道或者 $W\equiv0$，或者处处 $W\ge\epsilon$。在紧集 $\{W\ge\epsilon\}$ 上 $b$ 有正下盖，因为 $b=0$ 时整条轨道固定且 $W=0$。这给 (2)。若该紧集为空则只余固定情形。

[internal]: ../../20261211-ising-c4-03-even-channel/wing/internal.md
[common]: ../../20261211-ising-c4-03-even-channel/layer/transfer.md
[mixed]: ../../20261211-ising-c4-02-entropy/balance/mixed.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[table]: ../../20261211-ising-c4-02-entropy/beam/table.md
[trace]: ../../20261211-ising-c4-02-entropy/beam/trace.md
