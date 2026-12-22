# 单站热浴的正梯度核及其两端的场

考虑任意有限铁磁 Ising 图，允许任意有限实外场。把每站速率一的热浴生成元写成 $-H$，$H=\sum_i (I-P_i)$，$P_i$ 为给定其余自旋的条件期望。用 $\mu$ 表示平衡律。给定 $i$ 外配置 $\eta$，定义
$$
 d_i F(\eta)=F(\eta,i+)-F(\eta,i-),\qquad
 w_i(\eta)=\frac{\mu(\eta,i+)\mu(\eta,i-)}
                {\mu(\eta,i+)+\mu(\eta,i-)} .
$$
于是 $d=(d_i)_i$ 从 $L^2(\mu)$ 映到 $\mathcal H=\bigoplus_i L^2(w_i)$，$d^*d=H$。相对于已知的[局域一形式算子][memory]，下文采用另一种在梯度补空间上的延拓。新增性质是整个算子在 $(i,\eta)$ 的逐项基下非对角元非正，故其半群和预解式都逐项非负。由此可以同时保留热浴梯度两端的环境与站点，得到**同一份非负二端测度**，可用于一切非线性磁窗函数和一切传播时间。

## 有限图上的算子

固定 $i\ne j$，令 $\xi$ 是两站外配置，$A_{ij}U_i$ 表示按 $w_i$ 在给定 $\xi$ 下对 $\eta_j$ 平均。写
$$
 r_{ij}(\xi)=P(\sigma_j=+\mid \xi,\sigma_i=+)
              -P(\sigma_j=+\mid \xi,\sigma_i=-)\ge0.
$$
对 $U\in\mathcal H$ 定义
$$
       (M U)_i= U_i+\sum_{j\ne i}
                         \big(U_i-A_{ij}U_i-r_{ij} A_{ji}U_j\big).
                                                                    \tag{1}
$$
它在 $\mathcal H$ 上自伴、严格正定并满足 $M d=d H$。空间指标的移动只发生在原图正键上。

直接验算时，令 $a,b,c,d_0$ 是 $(++),(+-),(-+),(--)$ 的未归一联合权，固定 $\xi$，并令 $N=abc+abd_0+acd_0+bcd_0$。有
$$
 \begin{aligned}
 r_{ij}&=(ad_0-bc)/[(a+b)(c+d_0)],\\
 w_i(\xi,+)+w_i(\xi,-)&=N/[(a+c)(b+d_0)],\\
 A_{ij}\mathbf1_{\{\sigma_j=+\}}&= ac(b+d_0)/N .
 \end{aligned}
$$
此处未归一指尚未除以 $P(\xi)$，故第二行直接使用 $w_i$。前两行之积在 $i,j$ 互换下不变，得自伴性。又
$$
 \frac{a}{a+b}=\frac{ac(b+d_0)}N+r_{ij}\frac{ab(c+d_0)}N .
$$
逐项比较四个自旋取值的系数即得 $d_i P_j F=A_{ij}d_i F+r_{ij} A_{ji}d_j F$。由 $d_iP_i F=0$ 得交织式。因为非对角元非正，最小特征值有非零非负特征向量（变分中以绝对值替换）。该向量与严格正向量 $d\sum_i \sigma_i$ 内积非零，故在 $d$ 的像上投影后仍是同一最小特征值的非零特征向量。该子空间上的谱正是 $H$ 除常量外的谱，故 $M>0$。逐项非负的半群由指数级数对足够大常数 $c$ 和 $cI-M$ 得到。

记 $K_T=\int_0^T e^{-tM}\,dt$，$K_\infty=M^{-1}$。对任意 $0\le T\le\infty$，
$$
 \mathbb E[F(\sigma(0))(B(\sigma(0))-B(\sigma(T)))]
            =\langle dF,K_T dB\rangle_{\mathcal H}.                 \tag{2}
$$
$\sigma(\infty)$ 表示独立平衡样本。对所有 $T$，$K_T$ 和 $K_\infty-K_T$ 均逐项非负且半正定。这与仅仅知道递增函数的两时协方差非负不同，(2) 保留的两个梯度可以在两个任意环境上检验。相应核的任意非负时间分段也有这两个性质。

## 对一个核读出任意多窗

固定格距 $R^{-1}$ 和磁归一 $b>0$，定义
$$
       X(\zeta)= b\sum_i \zeta_i\delta_{i/R}
$$
并允许在一站使用 $[-1,1]$ 连续值。关联于 $p=(i,\eta)$ 的 $X_p$ 令 $\zeta_{\ne i}=\eta$、$\zeta_i$ 独立均匀取于 $[-1,1]$。对 $q=(j,\xi)$ 也作独立填充。设 $\mathcal K_T$ 是以下非负权的推前，
$$
    4 b^2 w_i(\eta) K_T(p,q)
       \quad\longmapsto\quad (i/R,X_p\,;\,j/R,X_q).                \tag{3}
$$
$K_T(p,q)$ 用矩阵元约定 $(K_T U)(p)=\sum_q K_T(p,q) U(q)$，权已显式写出。所得测度对交换两端对称，任意时间段上的增量仍半正定。在 $T=\infty$ 它的空间边际恰为
$$
         b^2\sum_{i,j}\operatorname{Cov}_\mu(\sigma_i,\sigma_j)
                         \delta_{(i/R,j/R)} .
$$
这是在 (2) 取两枚自旋。对光滑柱函数 $\Phi(X)=\phi(X(f_1),\ldots,X(f_m))$，令 $\partial_x\Phi(X)=\sum f_l(x)\partial_l\phi$。在 (2) 的右边作单站积分，有
$$
 \mathbb E\big[\Phi(X_0)(\Psi(X_0)-\Psi(X_T))\big]
    =\int \partial_x\Phi(U)\,\partial_y\Psi(V)\,
                              \mathcal K_T(dx,dU,dy,dV).             \tag{4}
$$
左边 $X_0,X_T$ 是实际自旋场。右端填充使 (4) 不含泰勒余项。

取两非负测试 $f,g$，用 $f(x)g(y)$ 乘测度再推前到 $u=U(f),v=V(g)$。所得 $\mathbb R^2$ 上的 Lebesgue 密度为
$$
  \Pr(X_0(f)>u,X_0(g)>v)-\Pr(X_0(f)>u,X_T(g)>v).                   \tag{5}
$$
用导数分别为任意光滑紧支函数的两个原函数代入 (4)，按层积分即得。当 $T=\infty$，(5) 是两个上尾指标的协方差。特别地，在翻号对称态，$f=g$，$Y=X_0(f)$ 且 $E Y^2=1$ 时，(5) 在 $T=\infty$ 给出概率，其矩为
$$
         E u^2= E v^2=\frac{E Y^4}{3},\qquad
         E u v=\frac{E Y^4-1}{4},\qquad
         E(u-v)^2=\frac{E Y^4+3}{6}.                               \tag{6}
$$
这来自在 (4) 取一次与三次或两次与两次多项式。因而在全尺度的严格四阶缺口下，两端环境的磁平方均值一致小于原场的磁平方均值。这里的环境不是平衡热浴在一个独立随机时刻的读数。

## 在两个空间块间的短时间费用

现在限制在三维临界最近邻原格的任意有限自由子图，可有任意实场。写 $G$ 为全空间临界零场二点，$\chi_r$ 为其盒行和。取非负站权 $f,g$，支撑的最大范数距离为 $L$。令 $v_f=d\sum_i f_i\sigma_i$。若 $T\ge1$，则
$$
    \langle v_f,K_T v_g\rangle
       \le C e^{-cL/\sqrt T}\sqrt{\langle f,G f\rangle\langle g,Gg\rangle},
 \qquad
    \langle v_f,K_T v_f\rangle
       \le C\chi_{\lceil\sqrt T\rceil}\sum_i f_i^2 .                 \tag{7}
$$
后一类热浴时钟上界在[零动量稿][memory]已有。此处第一式可以放入同一份二端环境测度，而不先丢去环境再取带符号的时间差。

令 $\lambda=T^{-1}$，$W$ 是按站乘 $e^{\alpha\varphi(i)}$ 的算子，其中 $\varphi$ 为到 $g$ 支撑的距离，截断于 $L$。跨站分块算子范数至多一，因 $A_{ij}$ 是条件平均且 $\|r_{ij} A_{ji}U_j\|_{w_i}^2\le\|U_j\|_{w_j}^2$，后者用前述双站平衡和 $r_{ij},r_{ji}\le1$。两向配对，$|\alpha|\le1$ 时有
$$
     \operatorname{Re}\langle U,W(M+\lambda)W^{-1}U\rangle
                  \ge \langle U,(M+\lambda-C\alpha^2)U\rangle .
$$
取 $\alpha=c\sqrt\lambda$ 使右边至少 $\langle U,MU\rangle$。以 $U=W(M+\lambda)^{-1}W^{-1}v_g$ 代回，用 $M$ 形式的 Cauchy 不等式给
$$
    \langle v_f,(M+\lambda)^{-1}v_g\rangle
    \le e^{-\alpha L}\sqrt{\langle v_f,M^{-1}v_f\rangle\langle v_g,M^{-1}v_g\rangle}.
$$
由逐项非负性 $K_T\le e(M+\lambda)^{-1}$，再用 (2) 及[任意场二点比较][DSS]得第一式。将 $f$ 分到边长 $\lceil\sqrt T\rceil$ 的小盒，单盒的 $G$ 二次型至多 $C\chi_{\lceil\sqrt T\rceil}$ 乘权的平方和。跨盒衰减对盒指标可和，得第二式。

对可能带符号的非线性 $F$，若 $|d_i F|\le 2f_i$，由 $K_T$ 正性和 (2) 仍有
$$
      E|F(\sigma(T))-F(\sigma(0))|^2
                 \le 2 C\chi_{\lceil\sqrt T\rceil}\sum_i f_i^2.
$$
若用方差归一的固定磁窗，$T=\delta R^2$，在[全尺度比较](../paper/statement.tex)的前提下，$R\to\infty$ 后上界为 $O(\delta^{3/4+\epsilon/2})$。对支撑相隔固定正距离的两个连续磁窗，由第一式可把 (3) 中 $[0,\delta R^2]$ 的整份非负权直接以 $C e^{-c/\sqrt{\delta}}$ 丢去。

## 两端环境在场极限下紧

取临界零场自由大盒内的试验，归一 $b$ 按全空间一个固定非负磁窗的方差选。可对任何预定尺度列先把盒子取得充分大，使所有有限批固定磁窗的静态律沿同一列逼近原无限格。以下只需这些窗的统一二阶及高阶矩上界，分别由增域和 Wick 得到。给定任意紧空间块 $D$，把 (3) 的两端空间位置限制在 $D$ 内，有如下统一界。对于每个正整数 $p$，有常数 $C_{p,D}$ 和 Schwartz 连续半范 $s$ 使
$$
  \int_{D\times\mathcal S'\times D\times\mathcal S'}
         (|U(k)|^{2p}+|V(k)|^{2p})\,d\mathcal K_\infty
                         \le C_{p,D} s(k)^{2p}.                      \tag{8}
$$
取足够大整数 $m$ 和正的 $h(x)=C_D(1+|x|^2)^{-m}$，使其在 $D$ 上至少为二。可取 $s(k)$ 使 $|k|\le s(k)h/2$。当 $s(k)>0$，取 $a=h$ 或 $h+k/s(k)$，则 $a\ge1$ 于 $D$，全空间由 $3h/2$ 上盖。在 (4) 取 $\Phi(U)=U(a)^{2p+1}/(2p+1)$、$\Psi(V)=V(a)$，即得
$$
        \int a(x)a(y)U(a)^{2p}\,d\mathcal K_\infty
            =\frac{E X_0(a)^{2p+2}}{2p+1}\le C_{p,D}.
$$
虽然 $h$ 只取多项式尾，有限格恒等式不受影响，右边统一界只需 $h$ 的和与平方和估计。取两种 $a$ 作差，得 (8)，另一端同理。零半范情形平凡。取 $p=1$，用 Hermite 基和充分大的负阶 Hilbert 范数求和，再用稍弱范数中的紧嵌入，得所述局部紧性。特别地，可一路按对角线抽取二端测度的局部弱极限。用光滑空间截断耗尽避免边界选取问题。若还要保留时间，配对端点测度加上时间坐标 $t/R^2\in[0,\infty]$，密度用 $e^{-tM}dt$ 代替 $K_T$。紧性不变，(7) 排除正空间分离时在时间零的质量。

沿任一场切线，极限的全时间二端测度以 (4) 表示一切光滑紧支磁窗柱函数的协方差。多项式增长的导数也允许，由 (8) 作一致可积。反过来，共同的全时间二端测度决定磁场律，因为 (4) 取一端为线性磁窗、另一端为多项式可递推全部矩，Wick 上界保证矩唯一性。该表示给出了各个切线内部共用、带空间位置和真实时间的正核。尚需证明不同切线选取相同的读数，或者只证明它们在 (4) 的测试上相同。

[memory]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-spde/work/memory-response.md
[DSS]: https://arxiv.org/abs/2107.09243
