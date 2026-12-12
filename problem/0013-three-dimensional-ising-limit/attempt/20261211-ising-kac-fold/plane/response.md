# 单直径条件互信息的高阶首项

沿用[圆盘](../transport/disk.md)与[数值极限 (2)](../transport/limit.md)的全部候选输入。$D$ 是平面单位圆盘，$A,B$ 为一条直径切成的两半。两个格距倒数 $R_n,S_n\to\infty$，分别收敛到体磁场切线 $X,Y$。报告是
$$
 U=W+s X_{R_n},\qquad V=W'+s Y_{S_n},\qquad s>0 .
$$
每一边都是给面格胞磁密度加独立标准白噪声，坐标按 $L^2(D)$ 归一，格胞必要时共同细化。用强度 $\lambda$ 的正核 $e^{\lambda U\cdot V}$ 作边际缩放，令 $J_n(s,\lambda)=I(V_A;V_B\mid U)$。

若 $X,Y$ 不同，由[单面恢复](../../20261211-tangent-uniqueness/fk/single.md)、面上分离点解析性、局部可积包络与矩确定性，面迹在 $D$ 上必有首次不同的偶数矩 $k\ge2$。写
$$
               M=E Y_{\rm plane}^{\otimes k}-E X_{\rm plane}^{\otimes k}.
$$
不要求 $k$ 是体场的首次不同阶。则
$$
 \boxed{\quad
  \lim_{s\downarrow0}s^{-2k}
    \lim_{n,\lambda\to\infty}J_n(s,\lambda)
     =\frac{1}{2k^2(k-2)!}
          \int_{A\times B\times D^{k-2}}|M|^2>0 .
 \quad}                                                            \tag{1}
$$
内极限允许任意相对速度，$s$ 最后下降。$k=2$ 已由[高斯线性项 (7)](../transport/fisher.md)证明，只有跨切口平方积分必定有限。$k\ge4$ 时下面证明全盘上的 $M\in L^2(D^k)$ 和 (1)。证明继承[体域响应稿 (6)–(9)](../transport/response.md)的换元办法，在计算相对熵**之前**单独处理两份有限格协方差。即使二点极限相同，有限格的二点核之差在全盘也未必有小的 Hilbert–Schmidt 范数。

## 线性校正

令 $C_n,H_n$ 是两份原格面信号的协方差，$P=I+s^2 C_n$，$Q=I+s^2 H_n$ 是整份报告的协方差。令 $L_0$ 为唯一正定解 $L_0 P L_0=Q$，即
$$
 L_0=P^{-1/2}(P^{1/2}QP^{1/2})^{1/2}P^{-1/2}.
$$
写
$$
 x=P^{-1/2}U,\qquad y=P^{-1/2}L_0^{-1}V .
$$
两边都是白化律，第二边白化后又作正交变换。$P,Q,L_0$ 在算子范数中都是 $I+O(s^2)$。固定 $s$ 时，$k\ge4$ 给 $C_n,H_n$ 同一算子范数极限，跨直径块亦有同一 Hilbert–Schmidt 极限，由[平面密度稿](../report.md)末节。因此
$$
          \|L_0-I\|_{\rm op}+\|(L_0)_{AB}\|_{\rm HS}
                        \ \longrightarrow\ 0                         \tag{2}
$$
于固定 $s$。对第二项，把与 $\mathbf1_A$ 的交换子作用于乘积、逆与正平方根，最后一项用 Sylvester 公式，见[数值极限稿](../transport/limit.md)末节。

取相对标准高斯 $\gamma$ 的密度 $p_s,q_s$ 分别对应 $x,y$。对不含 $s$ 的原信号 $Z$，用其自有协方差 $C$ 定义 $W_j(Z)$ 为生成函数 $E e^{\langle t,Z\rangle-\langle t,Ct\rangle/2}$ 在零处的 $j$ 阶导数张量。原信号各自翻号对称，$W_0=1$，$W_1=W_2=W_3=0$。由[平面密度稿的逐阶证明](../report.md#恢复完整密度)，原格 $W_j$ 在每个固定阶沿各自列强收敛于 $L^2(D^j)$，不需要 $C$ 本身有统一的平方积分。因直到 $k-1$ 阶的矩极限和协方差极限一致，$j<k$ 的两份 $W_j$ 极限相等，第 $k$ 阶的极限差恰为 $M$。这里识别可先用有限光滑测试作生成式的形式乘法，再用核的强极限。

令 $I_j$ 是 $j$ 重 Wiener 积分，$E_\gamma I_j(N)^2=j!\|N\|^2$。密度的第 $j$ 阶分别为
$$
  \frac{s^j}{j!}I_j((P^{-1/2})^{\otimes j} W_j(X_{R_n})),\qquad
  \frac{s^j}{j!}I_j((P^{-1/2}L_0^{-1})^{\otimes j} W_j(Y_{S_n})).
$$
取固定小 $s_0$ 使白化密度有一致二次矩。由正交性，$\|W_j\|/\sqrt{j!}\le C C_0^j$，因为 $s_0$ 处的白化矩阵逆有一致算子界。高斯超收缩将此界换为任一固定 $m\ge2$ 的 $L^m(\gamma)$ 界，只把 $C_0$ 乘 $\sqrt{m-1}$ 即可。因而小 $s$ 下 $j>k$ 的两边尾项各为 $O_m(s^{k+1})$。

以下沿 $s\downarrow0$ 取充分细的对角列。具体要求 (2) 左边为 $o(s^k)$，$j<k$ 的 $W_j$ 差为 $o(s^{k-j})$。每个固定 $s$ 上这都能做到，且可同时逼近 (1) 内极限及下文所需的其它固定 $s$ 极限。于是对任一固定有限 $m\ge2$，
$$
  p_s,q_s\to1,\quad s^{-k}(q_s-p_s)\to h=I_k(M)/k!
                   \quad\text{在 }L^m(\gamma).                     \tag{3}
$$
小 $s$ 下 $1/p_s$ 的任一固定次矩一致有界，由[白化密度稿 (5)](../../20261211-tangent-uniqueness/entropy/density.md)的好集证明，所用 Fisher 界改取[平面稿 (6)](../transport/fisher.md)。对数密度二阶导数的算子界为 $O(s^2)$，所以可按所需固定次幂取小 $s$。将 $(1+t)\log(1+t)-t$ 除以 $t^2$，所得有界函数在零点的值为 $1/2$。以 $t=(q_s-p_s)/p_s$ 代入，由 (3) 与负矩界，
$$
              s^{-2k}D(q_s\gamma\Vert p_s\gamma)
                           \to \tfrac12\|h\|_2^2 .                   \tag{4}
$$

## 比较映射的导数

在有限表上先取 $\lambda\to\infty$，记全盘的二次最优映射为 $T$，$J=DT$，则[固定网格极限 (2)–(3)](../transport/response.md)适用，包括 $J$ 的谱在 $1+O(s^2)$ 内。定义 $y=x+v(x)$，这里
$$
             v(x)=P^{-1/2}L_0^{-1}T(P^{1/2}x)-x .
$$
该映射把 $p_s\gamma$ 送到 $q_s\gamma$。它在白化坐标下不一定是普通二次最优映射。所需的是 $B=I+\nabla v$ 与 $L_0^{-1/2}J L_0^{-1/2}$ 相似，相似变换由 $P^{-1/2}L_0^{-1/2}=I+O_{\rm op}(s^2)$ 实现。故
$$
      \operatorname{tr}(B-I)-\log\det B
                 =(\tfrac12+O(s^2))\|\nabla v\|_{\rm HS}^2.
$$
白化后第一边际对 Lebesgue 的负对数密度 $V_p$ 满足 $\|\nabla^2 V_p-I\|_{\rm op}=O(s^2)$。由双 Lipschitz 换元和一次分部积分，
$$
 D(q_s\gamma\Vert p_s\gamma)
  =E_{p_s\gamma}\left[
       \operatorname{tr}(B-I)-\log\det B+
       \int_0^1(1-t)v^{\mathsf T}\nabla^2V_p(x+tv)v\,dt\right] .
$$
有限表之外补纯噪声及恒等映射即可。因此
$$
       E_{p_s\gamma}(\|v\|^2+\|\nabla v\|_{\rm HS}^2)/s^{2k}
                      \to \|h\|_2^2.                                \tag{5}
$$
这是相对完整线性高斯映射的误差。未把有限格上的 $L_0-I$ 当作全盘 Hilbert–Schmidt 小量。

对光滑紧支的柱函数 $g$，令 $\mathcal L=\Delta-x\cdot\nabla$。推前等式一阶展开和 (3)、(5) 给 $E_{p_s\gamma}\langle v/s^k,\nabla g\rangle\to E_\gamma hg$。又因 $E_{p_s\gamma}\|\nabla\log p_s\|^2=O(s^8)$，再作分部积分，有
$$
 E_{p_s\gamma}\left[
       \langle v/s^k,\nabla g\rangle+
       \langle\nabla v/s^k,\nabla^2g\rangle_{\rm HS}\right]
                       \to E_\gamma[h(-\mathcal Lg)] .
$$
事实上左侧正是 $v/s^k$ 与 $\nabla(-\mathcal Lg)-\nabla^2g\,\nabla\log p_s$ 的期望配对。由 $-\mathcal L(h/k)=h$ 及高斯恒等式 $E_\gamma(\|\nabla g\|^2+\|\nabla^2g\|_{\rm HS}^2)=E_\gamma|\mathcal Lg|^2$，用有限坐标 Hermite 多项式再光滑截断逼近 $h/k$，得到
$$
 E_{p_s\gamma}\left[
   \|v/s^k-\nabla(h/k)\|^2+
   \|\nabla v/s^k-\nabla^2(h/k)\|_{\rm HS}^2\right]\to0 .             \tag{6}
$$
逼近误差的换律由 (3) 和固定阶高斯混沌的高矩界保证，对 Hilbert 值的范数可逐分量用超收缩再用三角不等式。

回到原坐标，$J=L_0+L_0P^{1/2}\nabla v P^{-1/2}$。由 (2)、(5)–(6) 及对角列的选取，
$$
       s^{-2k}E\|J_{AB}\|_{\rm HS}^2
         \to E_\gamma\|\nabla^2_{AB}(h/k)\|_{\rm HS}^2
         =\frac{\|\mathbf1_{A\times B\times D^{k-2}}M\|^2}{k^2(k-2)!}.
$$
在 $J$ 的谱界下，[分块行列式 (3)](../transport/resolvent.md)的负对数为 $(1+O(s^2))\|J_{AB}\|_{\rm HS}^2$。固定网格极限有额外因子 $1/2$。由[数值极限 (2)](../transport/limit.md)，上述对角列足以给出 (1)。右侧严格正用面上分离点的实解析延拓。若只知二点极限相同，仍不能把 (1) 的右侧设为零。
