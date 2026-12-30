# 在同一列尺度上控制四枚确定自旋

取精确临界、零场、最近邻三维 Ising 的无限体积自由态。记 \(Q_s=[-s,s]^3\cap\mathbb Z^3\)，\(G(x,y)=G(y-x)=\langle\sigma_x\sigma_y\rangle\)，\(q(s)=G(\lfloor s\rfloor e_1)\)，\(B_s=\sum_{z\in Q_s}G(z)^2\)，\(h_s=|Q_s|^{-1}\sum_{z\in Q_s}G(z)\)。令 \(U(a,b,c,d)\) 是四个自旋的联合四阶累积量。所有格点距离用最大范数。相差固定倍数时，体积常数吸收到比较常数中。

## 共同尺度的结论

存在无界二幂列 \(R\) 及 \(c>0\)，使每个这样的尺度、每个平移 \(u\)、每组 \(a,b,c,d\in u+Q_{R/64}\) 都满足
\[
                 -U(a,b,c,d)\ \ge\ c\,h_R^2/\log R.                    \tag{1}
\]
四点允许重合。若四点间距都至少 \(\delta R\)，其三个 Wick 配对之和 \(W\) 与 \(h_R^2\) 一致可比，故 \(-U/W\ge c_\delta/\log R\)。这条子列独立于 \(\delta\) 和四点的位置。把四点分别放入四枚任意预定的、满足上述几何的光滑正窗中积分，仍用同一列。例如每窗有 \(\asymp R^3\) 总权，且原宽窗方差的平方与 \(R^{12}h_R^2\) 同阶，故这四个分离探针在原场归一化下的混合缺口也至少为 \(c/\log R\)。把固定几何整体缩放进 \(Q_{1/64}\) 只改变常数和所用长度单位。

若 \(p_*=\liminf[-\log q(s)]/\log s<3/2\)，同一结论中的 \(1/\log R\) 可换成正常数，且可用尺度在二幂指标中有**正的上自然密度**。在这些尺度上取场的紧子列，固定四个分离的光滑测试的混合四阶缺口仍为正。已知紧性及矩传递在此使用。严格幂分支的非高斯性已有仓内证明，本结论增加的是尺度密度与对每个分离构形的统一量词。[宽窗反泡图下界](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md#L48-L65) · [场与矩](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

## 四个固定源的输入

记 \(g_i(x)=G(a_i,x)\)，\(t_x=\prod_{i=1}^4 g_i(x)\)，\(T=\sum_x w_x t_x\)。对任意有限支撑的确定权 \(w\ge0\)，定义配对 \(\pi=ij|kl\) 的量
\[
\begin{split}
 H_{ij}(x,y)&=g_i(x)g_j(y)+g_i(y)g_j(x),\\
 D_\pi(w)&=\sum_{x,y}w_xw_yG(x,y)^2 H_{ij}(x,y)H_{kl}(x,y).
\end{split}
\]
使用上游有限图换源不等式，对于两个不同配对，
\[
          -U(a_1,a_2,a_3,a_4)\ \ge\
          \frac{T^2}{(\sqrt{D_{\pi_1}}+\sqrt{D_{\pi_2}})^2}.            \tag{2}
\]
重合的端仍保留标签。也可以先对互异端使用原式，重合情形直接代入自旋平方等于一得到的四阶累积量，例如 \(-U(a,a,c,d)=2G(a,c)G(a,d)\)。固定源和权后作自由边界耗尽即可在无限态使用 (2)。这是本尝试采用的仓内数学输入。[固定四端原式 (14)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md#L192-L204)

## 选尺及证明

写 \(q_n=q(2^n)\)，\(s_n=2^{3n}q_n^2\)，\(b_n=B_{2^n}\)，\(v_n=s_n/b_n\)，从 \(n=0\) 起算。MMS 比较为 \(q(|z|_1)\le G(z)\le q(|z|_\infty)\)，且 \(q\) 单调。用内接的 \(\ell^1\) 球和一层外壳分别得
\[
       0<v_n\le C,\qquad b_{n+1}-b_n\le C s_n,\qquad
       \sum_{n=0}^{N} v_n\ \ge\ c\log(b_{N+1}/b_0).
\]
三维临界泡图下界给 \(b_N\ge c\sqrt N\)。这一选择没有对原两点的幂作假设。[Duminil-Copin–Panis, Remark 1.9, (1.42)](https://arxiv.org/html/2404.05700v2#S1.SS2.SSS3)

称 \(n\) 可用，若对于每个 \(1\le m\le n\) 都有 \(q_{n-m}\le6^m q_n\)。若第 \(m\) 步违反，则由 \(b_{n-m}\le b_n\) 得 \(v_n\le(8/36)^m v_{n-m}\)。将全部违反的指标、步长求和，得
\[
 \sum_{\substack{n\le N\\ n\ {\rm 不可用}}}v_n
       \le\sum_{m\ge1}(8/36)^m\sum_{j=0}^{N}v_j
       =\tfrac27\sum_{j=0}^{N}v_j.                                   \tag{3}
\]
故可用指标上的总和至少 \(c\log N-O(1)\)，无穷多个可用指标满足 \(v_n\ge c'/n\)。在可用 \(n\) 上，内各壳对 \(\sum_{Q_R}G\) 的贡献按 \((6/8)^m\) 求和，得到 \(h_R\asymp q_n\)，\(R=2^n\)。最内两三个格点也可由 \(q(1)\le6^n q_n\) 付出。

固定 \(u=0\)。在 \(R e_1/4\) 附近取半宽 \(R/64\) 的格盒 \(D\)（向最近格点取整），用 \(w=1_D\)。对所有指定外端及所有 \(x\in D\)，都有 \(cR\le |a_i-x|_\infty\le |a_i-x|_1<R\)。可用尺度的固定步二点比较给 \(g_i(x)\asymp q_n\)，与四端彼此的距离无关。因此
\[
       T\gtrsim R^3 q_n^4,\qquad D_\pi\lesssim R^3 B_R q_n^4.
\]
式 (2) 给 \(-U\gtrsim q_n^2 v_n\)。四端彼此分离时，另有 \(G(a_i,a_j)\asymp_\delta q_n\)。对宽窗方差，固定正平台给 \(V_R\gtrsim R^6 q_n\)，而 \(h_R\asymp q_n\) 和固定倍数 MMS 体积比较给相反上界。这证明 (1) 及其积分推论。

若 \(p_*<3/2\)，单调性将同一最慢幂传到二幂尺度，于是某个 \(\epsilon>0\) 和无界 \(N\) 满足 \(b_N\ge c s_N\ge 2^{\epsilon N}\)。在这些前缀，(3) 给可用指标的 \(v_n\) 总和至少 \(c_\epsilon N\)。因 \(v_n\le C\)，至少 \(c'_\epsilon N\) 个可用指标满足 \(v_n\ge c_\epsilon/2\)（可减小常数）。沿这些指标使用同一盒 \(D\) 即得正上密度结论。
