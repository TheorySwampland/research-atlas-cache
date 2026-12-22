# 三个轴距的弦差与相邻格点的曲率

设 $q(j)=\langle\sigma_0\sigma_{je_1}\rangle_{\beta_c}^{\mathrm f}$，令 $b=\log 2$、$d=\log 3$、$\theta=b/d$，沿用目标中的符号

$$
D_n=\log q(2n)-(1-\theta)\log q(n)-\theta\log q(3n),\qquad n\ge2.
$$

下文将 $D_n$ 精确写成同一格上两段曲率均值之差。分界点是 $\lambda n=(1+1/\theta)n$，约为 $2.585n$。这给出两个充分条件，一个只读 $[n,3n]$ 内的轴点，另一个控制相邻曲率的向上变差。原模型是否满足这些条件或更弱的目标级数，仍须证明。此前的三角核在对数半径上作用于连续谱近似，建立了弦差与尺度唯一性的关系。以下公式直接作用于原整数轴距，有限半径即成立。[此前的弦差与尺度唯一性](https://github.com/TheorySwampland/ising-model-cache/blob/d372d2292e33532965ff7c5309aaf8621546666d/research/critical-3d-ising-uniqueness-scale-path/work/axial-chord-curvature.md)

## 原格上的有序比较

令 $v_j=-\log q(j)$、$\ell_j=v_{j+1}-v_j$。原模型正转移谱给 $q(j)=\int_{[0,1]}s^j\,\nu(ds)$，其中 $\nu$ 的总质量为一。故 $q$ 非增，且 $q(j)^2\le q(j-1)q(j+1)$，于是 $\ell_j\ge0$ 随 $j$ 非增。三维临界下界 $q(j)\ge c j^{-2}$ 迫使 $\ell_j\to0$。MMS 也给出这里的轴向单调性。转移公式可直接用于临界点，亦可在亚临界取横截面上的单点测试，再以自由有限盒单调性及 $[0,1]$ 上概率测度的紧性令 $\beta\uparrow\beta_c$。[Aizenman–Duminil-Copin，命题 A.6，式 (A.22)–(A.23)](https://arxiv.org/html/1912.07973v4#A1.SS3) · [Duminil-Copin–Panis，式 (1.6)–(1.7) 与 MMS 比较](https://arxiv.org/html/2404.05700v2#S1)

置

$$
\kappa_j=\ell_{j-1}-\ell_j
 =\log\frac{q(j-1)q(j+1)}{q(j)^2}\ge0\quad (j\ge1),\qquad
b_j=\log\frac{j^2}{j^2-1},\qquad A_j=\frac{\kappa_j}{b_j}\quad(j\ge2).
$$

因为 $\sum_{j>k}\kappa_j=\ell_k$，对 $k=0,\ldots,n-1$ 求和得 $v_n-v_0=\sum_{j\ge1}\min(n,j)\kappa_j$。代入弦差即得

$$
D_n=\sum_{j>n}W_n(j)b_j A_j,\qquad
W_n(j)=(1-\theta)\min(n,j)+\theta\min(3n,j)-\min(2n,j). \tag{1}
$$

$W_n(j)$ 在 $j\le n$ 为零，其余三段依次为

$$
W_n(j)=
\begin{cases}
 -(1-\theta)(j-n), & n<j\le 2n,\\
 \theta j-(1+\theta)n, & 2n<j\le 3n,\\
 (2\theta-1)n, & j>3n.
\end{cases}
$$

对参考序列 $v_j=\log j$，$j\ge2$ 的相邻曲率恰为 $b_j$，且三半径弦差为零。更具体地，$\sum_{j>k}b_j=\log((k+1)/k)$ 对 $k\ge1$ 成立，将这一式在 $k=n,\ldots,3n-1$ 内求和即得 $\sum_{j>n}W_n(j)b_j=0$。因此 $M_n=\sum_{j>n}[W_n(j)]_+ b_j=\sum_{j>n}[-W_n(j)]_+ b_j>0$。分别除以 $M_n$ 定义概率 $\pi_{n,+}$、$\pi_{n,-}$，则

$$
D_n=M_n\big(\mathbb E_{\pi_{n,+}}A_j-\mathbb E_{\pi_{n,-}}A_j\big),\qquad
\operatorname{supp}\pi_{n,-}\subset(n,\lambda n),\qquad
\operatorname{supp}\pi_{n,+}\subset(\lambda n,\infty). \tag{2}
$$

总权有正的极限。将 $W_1$ 以同一最小值公式延至实数，用 $W_n(j)=nW_1(j/n)$、$b_j=j^{-2}+O(j^{-4})$ 作黎曼求和，得到

$$
\lim_{n\to\infty}M_n=\int_\lambda^\infty \frac{W_1(u)}{u^2}\,du
 =\theta\log\frac{3\theta}{1+\theta}.
$$

对任一固定 $n$，式 (2) 的远端均值可以完全从 $[n,3n]$ 算出。把所有 $j\ge3n$ 收到一个端点，其权为 $(2\theta-1)n\log(3n/(3n-1))/M_n$，取值为

$$
A_{\rm end}=\frac{\ell_{3n-1}}{\log(3n/(3n-1))}.
$$

这使用了 $\sum_{j\ge3n}\kappa_j=\ell_{3n-1}$。记 $U_n$ 为 $A_{\rm end}$ 与所有 $\lambda n<j<3n$ 的 $A_j$ 的最大值，$L_n$ 为 $n<j<\lambda n$ 的 $A_j$ 的最小值。于是 $[D_n]_+\le M_n[U_n-L_n]_+$。若这些区间满足 $\sum_{n\ge2}(\log n)[U_n-L_n]_+/n<\infty$，目标级数收敛。若 $A_j$ 最终非增，则 (2) 直接给出所有充分大 $n$ 上 $D_n\le0$。

相邻曲率还可由两个独立的原自旋副本在单键上的读数表示。令 $e=e_1$，$X_x=\sigma_x^{(1)}\sigma_{x+e}^{(2)}-\sigma_{x+e}^{(1)}\sigma_x^{(2)}$。独立性与平移不变性给出

$$
T_j=q(j-1)q(j+1)-q(j)^2=-\tfrac12\mathbb E[X_0X_{je}]
 =\tfrac12\iint(s-t)^2(st)^{j-1}\,\nu(ds)\nu(dt).
$$

因此 $T_j$ 自身也是正矩序列，$A_j=\log(1+T_j/q(j)^2)/b_j$。这个表示固定了一个可在原模型上估计的键观测量。

## 分部求和的正核

令 $B_n(k)=\sum_{j>k}W_n(j)b_j$，其中 $k\ge n$。式 (2) 中两侧的总权相等，且负权全在正权之前，所以 $B_n(k)\ge0$、$B_n(n)=0$。令 $[x]_+=\max(x,0)$。直接望远镜求和给出

$$
\begin{aligned}
B_n(k)
={}& W_n(k)\log(1+1/k)
 +(1-\theta)[\log(n/k)]_+\\
 &+\theta[\log(3n/k)]_+-[\log(2n/k)]_+ .
\end{aligned} \tag{3}
$$

事实上，$\sum_{j>k}\min(s,j)b_j=\min(s,k)\log(1+1/k)+[\log(s/k)]_+$ 对正整数 $s,k$ 成立。由此 $k\ge3n$ 时 $B_n(k)=(2\theta-1)n\log(1+1/k)$。在 $n<k<3n$ 用 $B_n(k)\le M_n$，合得 $B_n(k)\le C n/k$。

以下矩估计保证在每个固定 $n$ 可以对 (1) 做无穷分部求和。写 $Q(r)=\int s^r\,\nu(ds)$，对 $r>0$ 用 $s^r/Q(r)$ 倾斜，并令 $Y=-r\log s$。因 $Q(r)\ge c'(1+r)^{-2}$ 对晚实数成立，故

$$
\mathbb P_r(Y>u)\le e^{-u/2}Q(r/2)/Q(r)\le C(1+r)^2e^{-u/2}.
$$

从一与此上盖的较小者积分得 $\mathbb E_r Y^m\le C_m(1+\log r)^m$，$r\ge2$。$\log Q$ 的二、三阶导数分别为 $-\log s$ 的倾斜方差与负三阶中心矩，因而其绝对值依次为 $O((1+\log r)^2/r^2)$、$O((1+\log r)^3/r^3)$。以核 $1-|u|$ 在 $[-1,1]$ 积分二阶导数得 $\kappa_j$，对它再作一次格步差分可用三阶导数上盖。由 $b_j\asymp j^{-2}$ 与 $b_{j+1}-b_j=O(j^{-3})$ 得

$$
A_j=O((1+\log j)^2),\qquad
\Delta A_j=A_{j+1}-A_j=O\big((1+\log j)^3/j\big).
$$

于是 $B_n(k)A_{k+1}\to0$ 且 $\sum_{k>n}B_n(k)|\Delta A_k|<\infty$。利用 $B_n(j-1)-B_n(j)=W_n(j)b_j$，得到

$$
D_n=\sum_{k>n} B_n(k)\,\Delta A_k,\qquad
\sum_{n\ge N}\frac{\log n}{n}[D_n]_+
\le C\sum_{k>N}(\log k)[\Delta A_k]_+\quad(N\ge2). \tag{4}
$$

不等式由 Tonelli 和 $B_n(k)\le Cn/k$ 得出。故只需证明原格相邻曲率的向上变差有有限对数矩。已知矩上盖允许的向上变差仍大于这个充分条件。

## 单个格步的对数权

每个 $\Delta A_k$ 在 (4) 右侧换序前的精确系数是 $C_k=\sum_{n=2}^{k-1}(\log n)B_n(k)/n$。它满足

$$
C_k=K\log k-K\left(1+\frac{b+d}{3}\right)
       +O\left(\frac{1+\log k}{k}\right),\qquad K=\tfrac12 b(d-b). \tag{5}
$$

为证此式，令 $B(z)=\int_z^\infty W_1(u)\,du/u^2$，$z\ge1$。分部积分给出与 (3) 相同的公式，只须将其中 $W_n(k)\log(1+1/k)$ 改成 $W_n(k)/k$、把 $z$ 取为 $k/n$。故 $B_n(k)=B(k/n)+O(n/k^2)$，这一步在 $C_k$ 中的总误差为 $O((1+\log k)/k)$。函数 $g(x)=B(1/x)/x$ 在 $[0,1]$ 上为 Lipschitz 函数，在 $0<x\le1/3$ 上恒等于 $2\theta-1$。以 $x=n/k$ 作黎曼求和，分别对常数项及 $\log x$ 项积分，得到

$$
C_k=(\log k)\int_1^\infty B(z)\frac{dz}{z}
      -\int_1^\infty B(z)\log z\frac{dz}{z}
      +O\left(\frac{1+\log k}{k}\right).
$$

这里 $\log x$ 在首个小区间上的积分绝对值为 $(1+\log k)/k$，其余区间用单调性即可控制近零端的黎曼和误差。最后，$\int_1^\infty B(z)\,dz/z$ 等于 $\int_1^\infty W_1(u)\log u\,du/u^2$，另一积分等于 $\tfrac12\int_1^\infty W_1(u)(\log u)^2\,du/u^2$。对 $m=1,2$，令 $v_m(r)=\int_1^\infty\min(r,u)(\log u)^m\,du/u^2$。在 $r\ge1$，写 $t=\log r$，则 $v_1(r)=t^2/2+t+\mathrm{const}$、$v_2(r)=t^3/3+t^2+2t+\mathrm{const}$，直接求导即可验证。分别对它们取 $(1-\theta)v_m(1)+\theta v_m(3)-v_m(2)$，即得 (5) 中的两项常数。
