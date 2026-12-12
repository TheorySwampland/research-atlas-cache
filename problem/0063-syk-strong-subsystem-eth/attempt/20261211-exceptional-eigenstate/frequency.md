# 切口曲率的频率集中界

**结论**　对 [#63](../../problem.md) 的原四次系综，中心谱序的每个确定切口上，任意频率窗的正曲率期望均有线性上界，精度到 $N^{-2+\epsilon}$。全谱平均切口的情形还可先对窗口位置取上确界。以下是纸面证明。没有对所有切口的样本内最大值作这一断言。

按 [curvature.md](curvature.md) 写 $D=2^{N/2-1}$，$\tau=D^{-1}\operatorname{Tr}$，$H=\sum_\alpha J_\alpha V_\alpha$，$M=\binom N4$，$V_\alpha=\Gamma_\alpha/\sqrt M$，$\lambda_i$ 为正宇称递增谱，$\omega_{ij}=\sqrt N(\lambda_j-\lambda_i)$，$T_{ij}=\sum_\alpha|(V_\alpha)_{ij}|^2$。置

$$
 R_m(B)=\frac1D\sum_{i\le m<j}\frac{T_{ij}\mathbf1_{\{\omega_{ij}\in B\}}}{\lambda_j-\lambda_i},
 \qquad
 \mathcal K_N(B)=\frac1D\sum_{m=1}^D R_m(B).
$$

本篇的集合参数即[该文](curvature.md)的指示函数测试。任取固定 $\epsilon>0$、$0<a<1/2$，对所有 $\eta>0$，

$$
 \boxed{\quad\mathbb E\sup_x\mathcal K_N([x-\eta,x+\eta])
       \le C_\epsilon(\eta+N^{-2+\epsilon}) ,\quad}
\tag{1}
$$

$$
 \boxed{\quad
 \sup_{aD\le m\le(1-a)D}\ \sup_x
       \mathbb E R_m([x-\eta,x+\eta])
       \le C_{\epsilon,a}(\eta+N^{-2+\epsilon}) .
 \quad}
\tag{2}
$$

## 高概率的分布函数精度

固定 $0<\alpha<\min(1/2,\epsilon)$，写 $h=N^{-5/2+\alpha}$，$s=\sqrt N h=N^{-2+\alpha}$。记 $G_N(y)=\int_{-\infty}^y p_N(x)\,dx$，其中 $p_N$ 为 [propagation.md (23)](propagation.md) 的修正密度，$F_N$ 为正宇称经验分布函数。下文用到对每个固定 $B>0$，

$$
 \Pr\{\|F_N-G_N\|_\infty>h\}=O_{\alpha,B}(N^{-B}).
\tag{3}
$$

这里补出 (23) 从平方均值到高概率所需的论证。在其 Fourier 证明中取宽度 $N^{-5/2+\alpha/2}$，把 $L^2$ 换成任意固定偶数 $L^{2q}$。中频上一致的 $O(N^{-\infty})$ 由 [propagation.md (1)](propagation.md) 与实轴迹的有界性得到。小频上的每个第 $r$ 阶高斯投影的 $L^{2q}$ 范数至多为 $C_q^r$ 倍的 $L^2$ 范数。为见此，写成对称系数张量 $c$ 与 $r$ 重 Wick 乘积的收缩，平方均值为 $r!\|c\|_2^2$。$2q$ 次矩的每个配对只在不同 Wick 乘积间连接，每一项至多为 $\|c\|_2^{2q}$。确实，对每条边的指标应用 Cauchy–Schwarz，把相连的两个因子各换为对此指标的平方和根，迭代至全部指标消去即可。配对至多 $(2qr-1)!!$ 个，这给出所需界。

因此在 [window.md 的余项求和](window.md) 中，把每项平方估计乘以 $C_q^{2r}$，缩小固定的小频常数 $b=b(q)$ 后，首段从 $r=3$ 开始的几何求和仍成立。对 $r\ge\lfloor\theta N\rfloor$ 逐项用 $\|\Pi_r F\|_2\le |v|^r/\sqrt{r!}$，乘 $C_q^r$ 后再求和仍有指数小界，并能提出 $|v|^3$ 控制零点。故整个分布函数误差的 $L^{2q}$ 范数为 $O_{q,\alpha}(N^{-5/2+\alpha/2})$。取足够大的固定 $q$ 即得 (3)。

## 全谱平均

对光滑函数 $G$ 写 $G[u,v]=(G(v)-G(u))/(v-u)$，相等时取导数。由 [curvature.md (6)](curvature.md) 和单谱，

$$
 2\mathbb E\mathcal K_N(\mathbb R)=\mathbb E\,\tau H F_N(H).
$$

另一方面，对 $\tau V_\alpha G_N(H)$ 作高斯分部积分，

$$
 \mathbb E\frac1D\sum_{i,j}T_{ij}G_N[\lambda_i,\lambda_j]
   =\mathbb E\,\tau H G_N(H)+O(M^{-1}).
\tag{4}
$$

显含 $J$ 的项只有 $G_N$ 中的径向修正
$\tfrac12(\|J\|^2/M-1)\int_{-\infty}^y h_2(x)\phi(x)dx$。把导数落在该系数上的部分求和，得到 $M^{-1}$ 乘 $\tau H$ 与一个一致有界的矩阵函数的迹配对，其期望绝对值为 $O(M^{-1})$。由 (3) 及高斯矩，(4) 左边与 $2\mathbb E\mathcal K_N(\mathbb R)$ 相差 $O(h)$。

对 $|\omega_{ij}|>s$，用 $G_N$ 代替 $F_N$ 的分差时，(3) 的优良事件上误差至多 $2s/|\omega_{ij}|$。由 [time.md (1)](time.md) 在 $s<|\omega|\le1$ 上按二的倍数分段、在 $|\omega|>1$ 上用总质量一，

$$
 \mathbb E\frac1D\sum_{|\omega_{ij}|>s}
       \frac{T_{ij}}{|\omega_{ij}|}\le C\log N.
$$

在坏事件上，这些远频分差至多 $C\sqrt N/s$ 加 $G_N$ 的 Lipschitz 常数，贡献任意多项式小。后者常数在 $\|J\|^2/M\le2$ 时有绝对上界，余下可用高斯尾。因此远频上分差替换给出 $O(s\log N)$ 的期望总绝对误差。对所有 $|\omega_{ij}|\le s$ 的项，包括对角项，$G_N$ 分差的加权绝对和除以 $D$ 后的期望为 $O(s)$，仍用 [time.md (1)](time.md)。从 (4) 的总量中扣除远频分差，利用 $F_N[\lambda_i,\lambda_j]=|j-i|/(D|\lambda_i-\lambda_j|)$，得到

$$
 \mathbb E\mathcal K_N([0,s])\le C s\log N .
\tag{5}
$$

任意中心的远频部分均受同一总误差和 $G_N$ 的 Lipschitz 常数乘相应转移质量控制。用 [time.md (1)](time.md) 的位置上确界及 $\alpha<\epsilon$ 得 (1)。

## 去半径

处理固定秩时，令 $r=\|J\|/\sqrt M$，$\widetilde H=H/r$，$z_i=\lambda_i/r$。球面方向和 $r$ 独立，$T_{ij}$ 不受缩放影响。写 $\widetilde F$ 为 $z_i$ 的分布函数，$G_0$ 为 $G_N$ 中去掉径向修正的确定函数。对任意固定 $B>0$，有

$$
 \Pr\{\|\widetilde F-G_0\|_\infty>C h\}=O_B(N^{-B}).
\tag{6}
$$

因为 $\widetilde F(y)=F_N(ry)$，且 $\int_{-\infty}^y h_2(x)\phi(x)dx=-y\phi(y)$。在 $|r-1|\le N^{-2+\alpha/2}$ 上，将 $G_N(ry)$ 展开，径向项与 $(r-1)y\phi(y)$ 抵消；余项为 $O((r-1)^2+N^{-1}|r-1|)=O(h)$，对所有 $y$ 一致。这一半径事件的补集概率比任意逆幂小。$G_0'$ 一致有界，在固定紧区间上一致趋于 $\phi$。特别地，对 $aD\le m\le(1-a)D$ 可确定地选紧区间内的 $y_m$，使 $G_0(y_m)=m/D$。由 (6)，

$$
 \max_{aD\le m\le(1-a)D}|z_m-y_m|\le C_a h
\tag{7}
$$

成立的失败概率比任意逆幂小。这里仅用 $G_0$ 在对应紧区间的严格单调性及两侧的余量。

### 两窗估计

对去半径的谱，记 $\widetilde P_I=\mathbf1_I(\widetilde H)$ 和 $\mathcal P(X)=\sum_\alpha V_\alpha X V_\alpha$。对任意两个长度至少为 $h$ 的确定区间 $I,J'$，

$$
 \mathbb E\,\tau\widetilde P_I\mathcal P(\widetilde P_{J'})
 \le C_\alpha\sqrt N\,|I|\,|J'| .
\tag{8}
$$

先证明单个长度 $h$ 的区间，中心为 $y$。若 $|y|>C\sqrt N$，取 $C$ 充分大，谱相交概率由 [density.md (3)](density.md) 证明中的算符范数矩和半径集中得指数小。以下取 $|y|\le C\sqrt N$。

把 [density.md (5)](density.md) 的向量整函数用在
$(H-y(1+r^2)I_D/2)/h$ 上，记所得函数为 $\mathcal F$，$p=\|\mathcal F\|^2$，$Z_{\mathcal F}=\sum_\alpha\|\partial_\alpha\mathcal F\|^2$。在 $|r-1|\le N^{-2+\alpha/2}$ 上，
$|yr-y(1+r^2)/2|\le C\sqrt N(r-1)^2=o(h)$。
故对原 $z_i\in I$，代入的实参数留在一个固定紧区间内。该整函数分差模平方在此处有正常数下界，例如充分大 $N$ 时可将参数限在 $[-1,1]$。对不同指标的矩阵元，移位导数是标量因而没有贡献。由 (6) 的计数上界和整函数的 $(1+|u|^2)^{-1}$ 衰减，$\mathbb E p\le C h$。再用各行 $T_{ii}\le C/N^2$（[time.md (5)](time.md) 的证明），有

$$
 \mathbb E\,\tau\widetilde P_I\mathcal P(\widetilde P_I)
 \le C h^2\mathbb E Z_{\mathcal F}+ C h/N^2+O(N^{-\infty}).
$$

上式最后项来自半径事件的补集，其中 $O(N^{-\infty})$ 表示小于任意固定逆幂。

复延拓中要把 $r^2$ 写为无共轭的 $\sum_\alpha Z_\alpha^2/M$，其中 $Z=\sqrt2 J+i g$，$g$ 为独立副本。[density.md](density.md) 中的指数增长估计只多出因子 $\exp(C|y|\,|J\cdot g|/(Mh))$。由 Cauchy–Schwarz 和
$\mathbb E e^{uJ\cdot g}=(1-u^2)^{-M/2}$（$|u|<1$），对数增长只多 $O(1+y^2/(Mh^2))$；这里 $|y|/(Mh)=o(1)$ 且 $y^2/M=O(N^{-3})$。所以复 Wick 与 Jensen 仍给

$$
 h^2\mathbb E Z_{\mathcal F}
 \le C(\mathbb E p)(h\sqrt N+N^{-2})
      +C h^2(\mathbb E p)\log(1/\mathbb E p)
 \le C\sqrt N h^2 .
$$

Taylor 逼近的可积性在此也成立，因为多项式近似的指数绝对上界中二次项系数为 $O(|y|/(Mh))=o(1)$，一次项对固定维数可直接用高斯尾。于是 $\mathbb E\tau\widetilde P_I(\mathcal P+C_0N^{-2}\mathrm{Id})(\widetilde P_I)\le C\sqrt N h^2$。括号内算符在 Hilbert–Schmidt 空间上半正定，故对两个长度 $h$ 的区间用两次 Cauchy–Schwarz 即得 (8)。对更长区间，用长度 $h$ 的区间覆盖并用 $T_{ij}\ge0$。

## 中心秩切口

用波浪号标记以 $z_i$ 代替 $\lambda_i$ 的秩切口。定义能量切口
$$
 C(y;B)=D^{-1}\sum_{z_i\le y<z_j}
 \frac{T_{ij}\mathbf1_{\{\sqrt N(z_j-z_i)\in B\}}}{z_j-z_i}.
$$

### 总量和局部平滑

写 $U_m=-D^{-1}\sum_{i\le m}z_i$，$U(y)=-D^{-1}\sum_{z_i\le y}z_i$。由精确 Ky Fan 积分和 $\mathbb E r/\mathbb E r^{-1}=1-1/M$，

$$
 2\mathbb E\widetilde R_m(\mathbb R)=(1-1/M)\mathbb E U_m.
\tag{9}
$$

对非负光滑紧支撑函数 $q$，还成立

$$
 2\mathbb E\int C(y;\mathbb R)q(y)\,dy
  =(1-1/M)\mathbb E\int U(y)q(y)\,dy
   -\frac1D\mathbb E\sum_i(T_{ii}-z_i^2/M)\,q(z_i).
\tag{10}
$$

取 $G'=q$，对 $\tau V_\alpha G(\widetilde H)$ 作高斯分部积分并求和。
$\partial_\alpha\widetilde H=r^{-1}(V_\alpha-\widetilde H J_\alpha/(Mr))$，
故左边未积分项为 $(\mathbb E r)\mathbb E\tau\widetilde H G(\widetilde H)$，导数项带 $\mathbb E r^{-1}$ 和径向扣除 $D^{-1}\sum_i z_i^2 q(z_i)/M$。分差的非对角部分给两倍的 $C$ 积分，对角部分移到右边，由 $\operatorname{Tr}\widetilde H=0$ 可把 $\tau\widetilde H G(\widetilde H)$ 写为 $U$ 积分。这证明 (10)。原点可先截断再取极限，$r^{-1}$ 可积且函数有界。括号里 $0\le T_{ii}-z_i^2/M\le C/N^2$，由 Cauchy–Schwarz 及上述单态界。

令 $q$ 为以 $y_m$ 为中心、半宽 $h$ 的光滑概率核，$\|q\|_\infty\le C/h$。由 (6)、(7)，$\mathbb E|U_m-\int Uq|\le C_a h$ 且 $\mathbb E D^{-1}\sum_i q(z_i)\le C_a$。坏事件上可用 $\|\widetilde H\|\le C\sqrt M/N$，见 [time.md (5)](time.md)。因此 (9)、(10) 的左边之差为 $O_a(h+N^{-2})$。

### 扣除远频

对 $\sqrt N(z_j-z_i)\le s$，若跨越平滑核中的切口，则两个能量都在 $[y_m-2h,y_m+2h]$ 中。积分后每对的因子 $\int_{z_i}^{z_j} q(y)\,dy/(z_j-z_i)\le C/h$，故 (8) 给
$\mathbb E\int C(y;[0,s])q(y)\,dy\le C s$。

对 $z_j-z_i>h$，比较秩切口和核内各能量切口。由 (7)，若跨越指示量不同，至少一个端点在 $y_m$ 附近长度 $O_a(h)$ 的确定区间。将距离按 $2^l h<z_j-z_i\le2^{l+1} h$ 分层，另一端点在长度 $O_a(2^l h)$ 的区间。用 (8) 后每层误差至多 $C_a\sqrt N h=C_a s$。由 $\|\widetilde H\|\le C\sqrt M/N$ 只需 $O(\log N)$ 层。坏事件上的远频切口不超过 $1/h$。所以
$$
 \mathbb E\left|\widetilde R_m((s,\infty))-
          \int C(y;(s,\infty))q(y)\,dy\right|\le C_a s\log N .
$$

从总量扣去这一部分，得到 $\mathbb E\widetilde R_m([0,s])\le C_a s\log N$。

对任意宽 $2\eta$ 的频率窗，先令 $\eta\ge s$。若中心 $x\le 2\eta$，从 $s$ 到 $3\eta$ 作上述二倍分层，在 (7) 的好事件上两端均落在长度 $O_a(2^l h)$ 的确定区间。由 (8)，除以距离后每层至多 $C_a2^l s$，合计 $O_a(\eta)$。若 $x>2\eta$，跨越切口的第一个能量落在长 $O_a(x/\sqrt N)$ 的确定区间。以长度 $\eta/\sqrt N$ 分成 $O_a(x/\eta)$ 块，每块对应的第二个能量限于长 $O(\eta/\sqrt N)$ 的区间。距离倒数至多 $2\sqrt N/x$，再次由 (8) 得到 $O_a(\eta)$。这些远频比较的坏事件均可用 $1/h$ 的粗界。

故对去半径谱有 $\sup_x\mathbb E\widetilde R_m([x-\eta,x+\eta])\le C_a(\eta+s\log N)$，小于 $s$ 的半宽可先放宽到 $s$。给定半径 $r$，把中心和半宽分别除以 $r$ 并在切口值前乘 $r^{-1}$ 即恢复原谱。因 $\mathbb E r^{-2}=M/(M-2)$，得到 (2)。

## 范围

由 (1)，[projection.md (4)](projection.md) 中可取任意 $\delta_N D^2\le N^{4-\xi}$，其中 $\xi>0$ 固定。将该文 (5) 中的能隙上限乘以 (1) 的曲率估计，取 $\epsilon<\xi$，便有长距离分块所需的 $o(N^2)$ 期望界。(2) 则在不平均切口的情况下给出中心秩上的期望上界。它未把 $1/D$ 归一化改成未归一化估计，尚不足以证明 [bending.md (6)](bending.md)。
