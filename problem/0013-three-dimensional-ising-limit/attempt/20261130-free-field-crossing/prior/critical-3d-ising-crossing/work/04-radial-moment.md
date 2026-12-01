# Radial spectral measure 与 crossing moment problem

## 1. Radial Gram kernel

固定一个参考 antipodal pair configuration，令
\[
v_\sigma=|\Psi_{\sigma\sigma}(r_0\hat n,-r_0\hat n)\rangle,\qquad
v_\epsilon=|\Psi_{\epsilon\epsilon}(r_0\hat n,-r_0\hat n)\rangle,
\qquad 0<r_0<1.
\]
在 radial quantization 中改变 pair separation 等价于作用 dilation evolution。吸收 convention-dependent 的固定归一化后，
\[
v_a(t)=|\Psi_{aa}(r_0e^{-t}\hat n,-r_0e^{-t}\hat n)\rangle
=e^{-tD}v_a,\qquad a\in\{\sigma,\epsilon\}.
\]
于是
\[
K_{ab}(t,s)=\langle v_a(t)|v_b(s)\rangle
=\langle v_a|e^{-(t+s)D}|v_b\rangle .
\]

对任意有限组 \(t_i\) 与系数 \(c_{i,a}\)，
\[
\sum_{i,j,a,b}\overline c_{i,a}K_{ab}(t_i,t_j)c_{j,b}
=\left\|\sum_{i,a}c_{i,a}e^{-t_iD}v_a\right\|^2\ge0.
\]
所以 \(K_{ab}(t,s)\) 是 matrix-valued positive Hankel kernel。并且对 \(\tau>0\)，
\[
(-1)^n\frac{d^n}{d\tau^n}
\langle v_a|e^{-\tau D}|v_b\rangle
=\langle v_a|D^ne^{-\tau D}|v_b\rangle
\]
对每个 \(n\ge0\) 构成半正定矩阵，因为 \(D\ge0\)。

## 2. Matrix-valued Laplace representation

令 \(P_D(dE)\) 为 dilation generator 的谱测度，定义
\[
d\mu_{ab}(E)=\langle v_a|P_D(dE)|v_b\rangle .
\]
则 \(\mu=(\mu_{ab})\) 是有限 positive-semidefinite matrix-valued measure，并且
\[
K_{ab}(\tau)=\int_{[0,\infty)}e^{-\tau E}\,d\mu_{ab}(E).
\]
这是谱定理的直接结果。有限矩阵值测度的 Laplace transform 在 \(\tau>0\) 唯一确定测度。因此若知道完整径向 Gram kernel，而不只是有限个导数值，就能唯一恢复 pair-state cyclic subspace 中的 dilation spectral measure。

若 pair state 位于 OPE convergence radius 内，则它对 \(D\) 有正指数矩：存在 \(\eta>0\) 使
\[
\|e^{\eta D}v_a\|<\infty.
\]
因此对应的标量正测度 \(c^\dagger\mu c\) 有指数尾；其 Stieltjes moment problem 满足 Carleman determinacy。故在该解析性假设下，完整的 dilation moments 不会因 moment indeterminacy 丢失谱信息。

这只解决 dilation-energy measure 的确定性；spin/primary resolution 还需要下面的 conformal-generator filter。

## 3. Spin-2 primary measure

在 even pair-state sector 定义
\[
P_2=\mathbf1_{\{0\}}(A_2),\qquad
A_2=Q+(J^2-6)^2.
\]
上一份表示论计算给出
\[
A_2|_{\ker P_2}=0,\qquad A_2|_{\operatorname{ran}(1-P_2)}\ge4.
\]
因此
\[
\|e^{-sA_2}-P_2\|\le e^{-4s}.
\]
又因为 \(A_2\) 与 \(D\) 强对易，可以定义 primary-filtered radial kernel
\[
K^{(2)}_{ab}(\tau)
=\langle v_a|e^{-\tau D}P_2|v_b\rangle
=\lim_{s\to\infty}
\langle v_a|e^{-\tau D}e^{-sA_2}|v_b\rangle .
\]
有限 \(s\) 的误差满足
\[
\left|
K^{(2)}_{ab}(\tau)
-\langle v_a|e^{-\tau D}e^{-sA_2}|v_b\rangle
\right|
\le e^{-4s}\|v_a\|\,\|v_b\|.
\]

相应的 primary spectral measure 为
\[
d\mu^{(2)}_{ab}(E)
=\langle v_a|P_2P_D(dE)|v_b\rangle,
\qquad
K^{(2)}_{ab}(\tau)
=\int e^{-\tau E}\,d\mu^{(2)}_{ab}(E).
\]
在 isolated dimension \(\Delta\) 处，
\[
M_{ab}(\Delta)=\mu^{(2)}_{ab}(\{\Delta\})
=\langle v_a|P_{\Delta,2}|v_b\rangle .
\]
单个非简并 spin-2 primary 的 atom 是
\[
M(\Delta)=c_\Delta
\begin{pmatrix}
\lambda_{\sigma\sigma\mathcal O}^2&
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}\\
\lambda_{\sigma\sigma\mathcal O}\lambda_{\epsilon\epsilon\mathcal O}&
\lambda_{\epsilon\epsilon\mathcal O}^2
\end{pmatrix}.
\]
因此 decoupling 是一个 matrix-valued spectral atom 的消失，而不是把某个有限 Gram matrix 的小特征值直接解释为 null state。

## 4. 对 crossing bootstrap 的意义

这给出一个更精确的图像：
\[
\text{pair-state Gram kernel}
\longleftrightarrow
\text{positive matrix-valued spectral measure}
\longleftrightarrow
\text{OPE coefficient atoms}.
\]
Crossing 再把不同 pairings/configurations 的这些 Laplace kernels 联系起来。故 mixed crossing 可以看成带正矩阵值谱测度的 functional moment problem。

它也定位了 Chiang–Poland §6 中“无限 Gram hierarchy 是否恢复 conformal-block bootstrap”的真正缺口：
- 完整径向 kernel 的 Laplace transform 唯一确定 dilation measure；
- primary/spin resolution 需要把 \(P_2\) 这样的 conformal-generator filter 纳入 probe algebra；
- 从有限导数 Gram matrices 到完整 kernel，需要证明 probe-space density、uniform OPE-tail control，以及 filter approximation 与谱极限可交换。

\(A_2\) 的显式 gap 4 已给 primary projection 一个指数误差界；剩下的困难是把 \(e^{-sA_2}\) 与 \(e^{-\tau D}\) 以有限 conformal-generator words 近似，并在有限阶 crossing data 中控制截断误差。

## 5. Isolated spin-2 atom 的双滤波器

假设候选维数 \(\Delta_*\) 在 spin-2 primary spectrum 中是孤立的：
\[
\operatorname{dist}\!\left(
\Delta_*,
\operatorname{Spec}(D|_{P_2\mathcal H})\setminus\{\Delta_*\}
\right)\ge\delta>0.
\]
定义两个强对易的正收缩算子
\[
F_{\eta,s}
=e^{-\eta(D-\Delta_*)^2}e^{-sA_2}.
\]
则
\[
\boxed{
\left\|F_{\eta,s}-P_{\Delta_*,2}\right\|
\le e^{-\eta\delta^2}+e^{-4s},
\qquad
P_{\Delta_*,2}=\mathbf1_{\{\Delta_*\}}(D)P_2.
}
\]
证明：在 \(P_2\mathcal H\) 上，\(e^{-sA_2}=1\)，而第一个 heat filter 对孤立的 \(D=\Delta_*\) eigenspace 以误差 \(e^{-\eta\delta^2}\) 收敛；在正交补上，\(e^{-sA_2}\) 的范数至多 \(e^{-4s}\)，且第一个因子是收缩算子。

因此
\[
M^{(\eta,s)}_{ab}
=\langle v_a|F_{\eta,s}|v_b\rangle
\]
是 PSD 矩阵，并以显式算子范数误差收敛到孤立 primary 的 OPE atom。这里的谱间隔只要求在 spin-2 primary 子空间内成立；非 spin-2 states 由 \(A_2\) 的 gap 4 抑制。

## 6. Ising decoupling 的可检验表述

若文献中的候选 spin-2 branch 对应一个孤立 primary \(\mathcal O_*\)（维数记为 \(\Delta_*\)，不预设其精确数值），则
\[
\lambda_{\sigma\sigma\mathcal O_*}=0
\quad\Longleftrightarrow\quad
\mu^{(2)}_{\sigma\sigma,\sigma\sigma}(\{\Delta_*\})=0.
\]
若同时
\(\mu^{(2)}_{\epsilon\epsilon,\epsilon\epsilon}(\{\Delta_*\})>0\)，这只是 \(\sigma\sigma\)-channel decoupling；若整个 \(2\times2\) atom 消失，才表示它不耦合于这两个 even pair channels。


对任意维数窗口 \(I\)，
\[
M(I)=\mu^{(2)}(I)\succeq0
\quad\Longrightarrow\quad
|M_{\sigma\sigma,\epsilon\epsilon}(I)|^2
\le M_{\sigma\sigma,\sigma\sigma}(I)
   M_{\epsilon\epsilon,\epsilon\epsilon}(I).
\]
因此若能证明候选窗口内的 \(\sigma\sigma\) spin-2 spectral mass 趋于零，则 mixed mass 也必然趋于零；但 \(\epsilon\epsilon\) 对角 mass 可以保持正值。这正是 channel-specific decoupling 与完整 Hilbert-space null state 的区别。

下一步应先对候选维数窗口 \(I\) 构造
\[
M(I)=\mu^{(2)}(I)\succeq0
\]
的可认证上下界，再缩小窗口。只有在窗口质量的上界趋于零时，才能声称 exact decoupling。当前尚无这样的 Ising crossing certificate。
