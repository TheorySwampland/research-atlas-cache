# 一次揭示前的真实平面历史与二点唯一性

固定题面的三维最近邻临界零场无限自由态 $\mu$，记 $x=(t,z)\in\mathbb Z\times\mathbb Z^2$、$G(t,z)=E_\mu\sigma_0\sigma_{t,z}$、$q(n)=G(n,0)$。令
$$
 D_n(z)=G(n,z)-G(n+2,z),\qquad d_n=\sum_zD_n(z),\qquad n=0,1,\ldots .
$$
先给定时间 $-1$ 及以前的全部自旋，再在时间零平面按字典序揭示。$\mathcal H$ 是揭示原点前的全部资料，即负时间自旋和时间零平面上字典序严格小于原点的自旋所生的 $\sigma$ 代数。定义
$$
 F_n(z)=\frac{\operatorname{Cov}(\sigma_0,\sigma_{n,z}\mid\mathcal H)}
                 {\sqrt{\operatorname{Var}(\sigma_0\mid\mathcal H)}},\qquad
 M_n=\sum_{z\in\mathbb Z^2}F_n(z).
$$
这些量非负，除去昨天整层和今天已见的部分，更远的过去可以不读。对 $\mathcal H$ 上的原律 $\mu_{\mathcal H}$，记
$$
 dP_n=\frac{M_n^2}{E M_n^2}\,d\mu_{\mathcal H}.
$$

**结论。** 全部格层共同满足
$$
 \begin{aligned}
 E\sum_v F_n(v)F_m(v+z)&=D_{n+m}(z),\\
 E M_n M_m&=d_{n+m},\qquad E M_n\asymp d_n,\qquad d_n\sim4\pi n q(n).
 \end{aligned}                                                     \tag{1}
$$
所以比较两种深度的历史律，只需一个固定倍率。其 Hellinger 亲和度
$$
 A_n=\int\sqrt{dP_n\,dP_{2n}}=\frac{d_{3n}}{\sqrt{d_{2n}d_{4n}}}        \tag{2}
$$
有极限，当且仅当按题面固定正窗方差归一的二点函数在全实格距上有唯一极限。此时若 $A_n\to A$，协方差核正比于 $|x-y|^{-1-\eta}$，其中
$$
                         \eta=\frac{\log A}{\log(\sqrt8/3)} .
$$
按[平方泡的相对幂上界][upper]和[非高斯子列稿的两点幂下界][ng]，必有 $0<\eta<1/2$。两份稿件的相应输入仍有待外部复核。

按同一幂上界，存在固定 $\eta_0>0$ 使 $d_n\le C(n+1)^{-\eta_0}$。则 $P_n$ 的质量迁往极少见的历史。在原律下，任意 $0<a<\eta_0/2$ 都有
$$
                n^a M_n/\sqrt{d_{2n}}\ \longrightarrow\ 0
                  \quad\text{几乎必然，沿全部整数 }n.                 \tag{3}
$$
这个随机变量在平方偏置前的二次矩恰为 $n^{2a}$。对任意 $0<\epsilon<1$，$P_n(M_n<\epsilon)\le C\epsilon$，而 $\mu_{\mathcal H}(M_n\ge\epsilon)\le C d_n/\epsilon$。两点选择问题只剩下的亲和度 (2) 衡量两种稀有历史之间尚有多少重叠。这里没有证明该亲和度收敛。

## 一个无需格上角向误差率的通量计算

使用[尺度比较][comparison]的 $\chi_s\asymp s^3q(\lfloor s\rfloor)$ 和 $c(s/r)^{1+\gamma}\le\chi_s/\chi_r\le C(s/r)^2$（$1\le r\le s$，$\gamma>0$），及[任意协方差切线的径向性][radial]。先说明每个格向二阶差分都有
$$
 |L_iG(x)|\le C q(r)/r^2,\qquad r=|x|_\infty\ge4,\quad
                 L_w=T_w+T_{-w}-2,\quad T_wG(x)=G(x+w).              \tag{4}
$$
$L_i$ 指 $L_{e_i}$。沿坐标或面对角取 $w=\pm e_i$ 或 $w=\pm e_i\pm e_j$。若 $w\cdot x\ge cr$，(4) 对 $L_w$ 成立。用镜面 $w\cdot u=0$ 的反射 $\theta$，在非负侧以 $\langle u,v\rangle=G(v-\theta u)$ 形成正半定 Gram 空间。平移 $u\mapsto u+w$ 在这个空间给对称正压缩 $T$。对称性由 $\theta w=-w$ 给出，正性用平移后的镜面 $w\cdot u=-|w|^2/2$。对角方向是格点镜面，轴向也用到过键中点的镜面。后者可逐跨面键展开 $1+\tanh(\beta_c)\sigma_x\sigma_{\theta x}$ 证明。对未取商的有限向量 $v$，$\|T^k v\|$ 被系数绝对值和上盖，故迭代 $\|Tv\|^2\le\|v\|\|T^2v\|$ 得收缩及商空间上的良定义。

选 $a,b\asymp_c r$ 正整数，使 $v=x-(a+b)w$ 仍满足 $w\cdot v\ge cr/2$，置 $u=aw$。则 $G(x+\ell w)=\langle u,T^{b+\ell}v\rangle$。两向量的范数平方都是 $O_c(q(r))$，由各自至镜面距离及 MMS 得到。用 $\sup_{0\le\lambda\le1}\lambda^{b-1}(1-\lambda)^2\le C/b^2$ 即得结论。若 $|x_i|<r/4$，改取 $x_j=r$ 的方向（必要时反射），同时用 $e_j,e_j\pm e_i$，因为
$$
                 2L_i=L_{e_j+e_i}+L_{e_j-e_i}-(T_{e_i}+T_{-e_i})L_j.
$$
这是格上恒等式，末项的两个移位均可用轴向估计，证毕。常数吸收有界个小半径。

由第一差与长度 $\asymp r$ 的割线之差受 (4) 控制，可得 $|G(x+e_i)-G(x)|\le C q(r)/r$。当 $|z|_\infty\ge2(n+2)$，绕时间零的对称性和 (4) 给
$$
 0\le D_n(z)\le C(n+1)q(|z|_\infty)/|z|_\infty^2,\qquad
 \sum_{|z|_\infty>B(n+1)}D_n(z)\le C d'_n/B,                       \tag{5}
$$
其中 $B\ge4$、$d'_n=(n+1)q(n+1)$。第二式逐二倍环求和，用 $q(t)/q(s)\le Cs/t$。第一式非负也可由给定时间 $-1$ 整层后 $\sigma_0,\sigma_{n,z}$ 的平均条件协方差得到，见下节。内圈用一阶差分，故 $d_n$ 有限且 $d_n\le C d'_n$。

对 $R\to\infty$ 任取子列。由一阶估计和尺度比较，$G(\lfloor R x\rfloor)/q(\lfloor R\rfloor)$ 在远离零的紧集上一致抽出连续极限。尺度比较还给半径 $\delta$ 内的质量至多 $C(\delta+R^{-1})^{1+\gamma}$，没有接触项。在大半径有 $C/|x|$ 上盖。因此上述径向性定理适用，记极限为 $k(|x|)$，$k(1)=1$。在任一分离紧集，把格上单步差商换为固定小步长 $h$ 的差商，(4) 使误差至多 $C h+o(1)$。先在极限上比较任意两个小步长，得极限一阶导数连续，格上差商也在紧集上一致趋于该导数。于是取整数 $R=n$，先用紧集黎曼和再用 (5)，
$$
 \lim\frac{d_n}{n q(n)}
   = -2\int_{\mathbb R^2}\left.\partial_t k\!\left(\sqrt{t^2+|z|^2}\right)\right|_{t=1}\,d^2z
   = -4\pi\int_1^\infty k'(s)\,ds=4\pi .
$$
每条发散列均可这样抽取，故全整数极限成立。归一化二点的每一条分布切线由这类 $k$ 除以同一参考窗方差确定，反过来用 $k(1)=1$ 可恢复 $k$。

## 从整张平面到一枚未揭示的自旋

记 $\mathcal F_j=\sigma(\sigma_{t,z}:t\le j)$。给定第 $j$ 张格层后，两侧条件独立，且条件律互为反射。由最近邻 DLR 核和临界唯一性可获得该性质。具体地，在给定格层产生的任意外场下，任意有限个测试点对远边界的敏感性受同一自由图上零场的正负边界差控制，再由域单调性上盖于原格正负边界差，见 [Ding–Song–Sun][DSS] 与[临界磁化连续性][ADS]。所以
$$
 E[E(\sigma_{n,v}\mid\mathcal F_j) E(\sigma_{m,w}\mid\mathcal F_j)]
               =G(n+m-2j,w-v),\qquad n,m\ge j .
$$
时间 $-1$ 到时间零的两个预测之差，交叉矩是 $D_{n+m}(w-v)$。

先只读平面的有限方块，按同一字典序进行。读站 $u$ 之前记历史为 $\mathcal H_u$，对预测量 $Y$，这一步预测增量是
$$
 \frac{\operatorname{Cov}(Y,\sigma_{0,u}\mid\mathcal H_u)}
 {\sqrt{\operatorname{Var}(\sigma_{0,u}\mid\mathcal H_u)}}\,
 \frac{\sigma_{0,u}-E(\sigma_{0,u}\mid\mathcal H_u)}
 {\sqrt{\operatorname{Var}(\sigma_{0,u}\mid\mathcal H_u)}} .
$$
这是二元变量的正交分解。应用于两个未来自旋，增量交叉矩取第一个分式的乘积期望，跨步骤的项为零。令方块增大，每个固定站前的条件期望由鞅收敛传至整平面字典序，分母由有限能量一致下有界。需要排除求和中的质量逃往无穷。任意一步第一分式非负且有绝对常数上盖。对 $Y=\sigma_{n,v}$，其期望至多
$$
 C E\operatorname{Cov}(\sigma_{n,v},\sigma_{0,u}\mid\mathcal F_{-1})
 = C D_n(v-u).
$$
这里进一步揭示自旋使平均条件协方差不增，因为在已知资料下，两条件均值都随新知自旋单调，故其条件协方差由 FKG 非负。适用于无限资料的论断由有限图条件化及耗尽得到。于是用 (5) 作可和支配，整张平面的增量和正是 (1) 首式。对 $z$ 求和得到 Gram 等式和 $E M_n\le C d_n$。相同证明允许在平面按独立连续优先数排序，把优先数作为共同历史的一部分，等式仍然准确。

为证反向，进一步给定零平面上除原点外的全部自旋以及过去。原点条件符号方差仍一致下有界。由最近邻性，$n\ge1$ 时给定原点为正、负的未来均值之差，只依赖零平面其它自旋 $\xi$。它等于给正侧第一层 $(1,0)$ 的外场从 $-\beta_c$ 变到 $+\beta_c$ 所积分的协方差
$$
          \int_{-\beta_c}^{\beta_c}
                  \operatorname{Cov}_{h,\xi}(\sigma_{1,0},\sigma_{n,z})\,dh.
$$
固定 $\sigma_{1,0}$ 后的条件均值不依赖 $h$，故该协方差在这段场强内正比于 $\operatorname{Var}_{h,\xi}(\sigma_{1,0})$，又由有限能量上下可比于任一端值（也允许同为零）。对实际零平面取平均，得到 $E F_n(z)\ge cD_{n-1}(z)$。这是以一层正负比较代替[切片翻转的精确系数][flip]。求和并用 $d_{n-1}\asymp d_n$ 完成 (1)。

## 典型历史上沿全时间消失

$d_n$ 是 $[0,1]$ 上有限正测度的矩序列。事实上两个 Hankel 矩阵 $(d_{i+j})$、$(d_{i+j+1})$ 都半正定。首个由 (1) 给出。对第二个，取转移正压缩 $T$ 和时间零层方块的自旋和向量 $v$，除以方块面积平方根，考察
$$
           \langle v,T^{i+j+1}(1-T^2)v\rangle .
$$
该矩阵半正定，方块耗尽由 $D_{i+j+1}$ 可和得到所需极限。以矩阵 $d_{i+j}$ 为 Gram 的向量右移一位是对称正压缩，收缩性同 (4) 前的证明，用 $d_n$ 统一有界。取初向量的谱测度即可。因而
$$
 \|M_{n+1}-M_n\|_2^2=d_{2n}-2d_{2n+1}+d_{2n+2}\le Cn^{-2}d_n .
$$
并有更强的原律上盖 $E M_n\le C d_n$。在 $N\le n\le 2N$，把离散平方函数从左端展开，或用离散一维插值，可改进只用平方和的估计。具体在该段每个 $n$ 周围取长度 $K$ 的单侧子区间，$1\le K\le N/2$，得
$$
 E\max_{N\le n\le2N} M_n
 \le C(N/K)d_N+C\sqrt{K/N}\sqrt{d_N}.
$$
第一项是总和除以 $K$，第二项用段内差分平方和。取 $K\asymp N d_N^{1/3}$ 得 $C d_N^{2/3}$，其中 $d_N\gtrsim N^{-1}$ 保证整数舍入无碍。

为取得 (3) 的全部指数，可改用任意固定 $k$ 阶差分，$\|\Delta^k M_n\|_2\le C_k n^{-k}\sqrt{d_n}$ 由同一谱表示得到。长度 $K$ 内从端点做 $k-1$ 次离散 Taylor 多项式近似，余项至多
$$
 C_k K^{k-1/2}\left(\sum_{\text{段内}}|\Delta^k M_j|^2\right)^{1/2}.
$$
这是把 $\Delta^k M_j$ 与权 $\binom{l-j-1}{k-1}$ 求和再作 Cauchy–Schwarz。向左取段时用倒序。次数至多 $k-1$ 的多项式端值由该段绝对值均值乘 $C_k$ 控制，常数对 $K\ge2k$ 一致，由缩放到单位区间后的有限维范数等价和黎曼和得出。于是
$$
 E\max_{N\le n\le2N} M_n
 \le C_k[(N/K)d_N+(K/N)^{k-1/2}\sqrt{d_N}]
 \le C_k' d_N^{1-1/(2k+1)}
$$
取 $K\asymp N d_N^{1/(2k+1)}$。用 $d_{2n}\asymp d_N$，对 $N$ 的二幂求和，任取 $a<\eta_0/2$ 先选 $k$ 使 $a<\eta_0(1/2-1/(2k+1))$。所得非负随机级数期望有限，故 (3) 成立。两种历史的稀有事件界则直接用 $E[M_n^2;M_n<\epsilon]\le\epsilon E M_n$ 与 Markov 不等式。

## 从一对历史律确定所有尺度比

(2) 来自同一 $\mathcal H$ 上的非负性和 (1)。$A_n$ 由固定倍径比较一致离零。由 $d_n\sim4\pi n q(n)$，任何实际子列都可抽出局部一致极限 $d_{\lfloor nr\rfloor}/d_n\to H(r)=r k(r)$，其中 $H(1)=1$。$\log H(e^t)=f(t)$ 的一阶导数在全轴有界，这由 (4) 后的一阶估计和固定倍率壳比较得到。若 $A_n\to A$，在 $\lfloor n e^t/3\rfloor$ 应用 (2)，
$$
 f(t)-\tfrac12[f(t-\log(3/2))+f(t+\log(4/3))]=\log A .
$$
求导后 $f'$ 是两个平移平均的不动点。记 $b=\log(3/2)$、$c=\log 2$，迭代 $N$ 次给 $f'(t)=E f'(t-Nb+cJ_N)$，$J_N$ 为公平二项数。平移 $c$ 比较两个二项和，差的绝对值至多 $2\|f'\|_\infty\max_j P(J_N=j)\to0$。故 $c$ 为周期，代回原导数式，$b$ 也是周期。$b/c$ 无理，连续性使 $f'$ 为常数。代回得 $f(t)=-\eta t$，$\eta$ 正是 (2) 下的数。因此所有分离核的子列极限都相同，加上小尺度的一致可积性确定归一化协方差。

反过来，协方差唯一则 $k$ 唯一，沿 $R$ 和 $\lambda R$ 比较有 $k(\lambda r)=k(\lambda)k(r)$，故它为幂，(2) 收敛。取二幂并把相邻对数比求和可知幂指数等于 $\lim -\log q(n)/\log n$，于是得到上述严格范围。这个平均平移论证也见[两种热窗的真实后验][heat]，这里比较的概率由同一张已揭示平面的局部条件响应偏置产生。

[comparison]: ../../20261211-critical-magnetic-path/paper/scale.tex
[ng]: ../../20261211-critical-magnetic-path/ATTEMPT.md
[upper]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md
[heat]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/heat-pairing-odds.md
[flip]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/plane-flip-response.md
[radial]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/arbitrary-tangent-covariance.md
[DSS]: https://arxiv.org/abs/2107.09243
[ADS]: https://arxiv.org/abs/1311.1937
