# 长度截断后的一次低质量检验

ising-07，Lacia。取题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。沿用 t16w [远参考 (1)–(5)][far]、[径向试腿 (1)][trial]及[余弦传播 (3)](../wave/propagation.md)的候选前提。在同一磁权概率下假设无穷多个固定阶的磁系数在支撑上恒一。这里检验即使在[单个纵站][one]上，也能区别试腿与 06 [轻团 (5)–(6)][light]的量。只需一枚波的谱期望，不要求在取列之后恢复两整个张量因子的算子表示。

## 谱下盖

沿自由超滤取内部 Hilbert 超积，$M$ 为全内部质量，$\Lambda$ 为真长度。下标 $i$ 可包括直积分。记远参考稿的磁波为 $b_i$，
$$
          I f=[f(\Lambda)b_i],\qquad
          \|I f\|^2=\int_0^\infty |f(l)|^2 l^{2\alpha-1}\,dl,
          \qquad 0<\alpha\le\delta<1/4 .
$$
此式先对有界连续紧支窗使用。给任意有界向量列 $h=[h_i]$，不预设关于 $M$ 或 $\Lambda$ 的谱紧性。固定支在 $[0,L]$ 内的连续窗 $f$。令
$$
   W_f(s)=\lim_\omega
       \|\mathbf1_{\{M\le s\}}\overline f(\Lambda)h_i\|^2 .
$$
锐窗在每个原表示上作。则
$$
  \boxed{\quad
       \langle h,I f\rangle\ne0
        \quad\Longrightarrow\quad
       \liminf_{s\downarrow0}
           \left(\frac{\log(2/s)}s\right)^{2\alpha} W_f(s)>0 .
     \quad}                                                        \tag{1}
$$
特别只要在任一列 $s_j\downarrow0$ 上有 $W_f(s_j)=O(s_j^\gamma)$，$\gamma>2\alpha$，就有正交。这里指数用于范数**平方**。试腿与测试可在同一超积中共同变化。

取紧支光滑 $\chi$ 在 $[0,1]$ 恒一，记 $v_{R,i}=\chi(\Lambda/R)b_i$。对任意固定 $R>L$，任一由 $[-R+L,R-L]$ 内实偶概率的 Fourier 变换给出的函数 $p$，有
$$
       \langle h,I f\rangle
         =\lim_\omega \langle\overline f(\Lambda)h_i,
                                       p(M)v_{R,i}\rangle .        \tag{2}
$$
确实在每项中 $f(\Lambda)\cos(tM)$ 在 $|t|<R-L$ 时消去 $(1-\chi(\Lambda/R))b_i$，用伴随将传播施于短长度端即可，端点用强连续性。又
$\|(\cos(tM)-1)b_i\|\le t^2\|M^2 b_i\|/2\to0$
在该固定段一致，由远参考 (2) 的齐次正图保证。故 (2) 不需 $\|b_i\|$ 有界。

现取 $s\in(0,1/2)$，
$$
     m=\lceil 2\log_2(2/s)\rceil,\qquad R=L+2m/s,\qquad
     p(u)=\left(\frac{\sin(2u/s)}{2u/s}\right)^m .
$$
这正是 $m$ 份均匀窗卷积，$p(0)=1$，$|u|\ge s$ 时 $|p(u)|\le2^{-m}$。又 $\lim_\omega\|v_{R,i}\|=R^\alpha\|I\chi\|$。于是
$$
      |\langle h,I f\rangle|
       \le R^\alpha\|I\chi\|
                  \big(\sqrt{W_f(s)}+2^{-m}\|f\|_\infty\|h\|\big).
$$
第二项乘上 $R^\alpha$ 后仍趋零，故得 (1)。这里先对每个固定 $s$ 作超极限，末端才取 $s\downarrow0$。不把多项式次数与原磁波的尺度锁在一起。

## 轻团的读法

若 $h$ 来自 06 轻团稿 (5) 的两腿表示，$Z=i\partial_r$，
$$
      M^2=M_1^2/\tau+M_2^2/(1-\tau)+r^2,\qquad
      \Lambda^2=\tau\Lambda_1^2+(1-\tau)\Lambda_2^2+Z^2 ,
$$
则任取 $0\le j_s\le1$ 在 $[0,s]$ 取一、在 $[2s,\infty)$ 取零的连续窗，均有
$$
 \boxed{\quad
       \|j_s(M)\overline f(\Lambda)h\|^2
          \le C Ls\|f\|_\infty^2\|h\|^2 .
     \quad}                                                        \tag{3}
$$
右端与两团份额 $\tau$ 无关。先在 $Z$ 表示截到 $|Z|\le L$，再在 $r$ 表示截到 $|r|\le2s$，中间普通 Fourier 核给此界，允许任意重数。此处只用各质量项与 $r$ 强交、各长度项与 $Z$ 强交。由此 (3) 对移动份额、其混合及再取超极限都保留，包含 $\tau\downarrow0$ 时纵坐标只读到一个偏心点的情形。只须保留每个固定 $f,j_s$ 的这一标量极限。因 $W_f(s)$ 不超过该量，(1) 即排除重叠。

06 的去平均也可同时保留足够的界。以下只说**可选择**，不声称任意抽取都满足。取一份可数稠密窗表 $f_l$，在 $L^2(\lambda^{2\alpha-1}d\lambda)$ 稠密即可，$s_j=2^{-j}$，$l,j\ge1$。把每个 $(l,j)$ 的 (3) 左端加入该稿去平均的有限测试表，先作原来两重极限，因各窗连续，其平均上盖为 $C_l2^{-j}$，可取 $C_l\ge1$。按原向量平方范数重权后，在单位分量上这仍是同一平方期望。每次只留有限表，将平均上界放宽至 $2C_l2^{-j}$，若去掉超过
$$
                   2^{l+8} C_l(1+j)^2 2^{-j}
$$
的部分，按 Markov 不等式，所有删项的总概率小于 $1/8$。故与原质量、长度尾截断及趋零的纵窗和自旋损失相容。取表递增的对角列，所得普通代表对每个 $l$ 都有 (1) 所需的严格小量。若需上述试腿，仍须在同一空间中比较，例如先保留磁权直积分，并有相应两腿表示时使用。仅在固定切线上做去平均，只得到该切线上的低质量上盖。

**未决。** 对于一般偏心单点或不可见高自旋，尚无 (3) 或 (1) 所需的小量。仅凭纵律为单点，未推出两腿表示。可先试对一次有界长度窗后的低质量平方谱取得任意高于 $2\alpha$ 的幂，允许稀疏尺度及任意固定的对数损失。

[far]: ../../20261211-conformal-locality/marginal/far.md
[trial]: ../../20261211-conformal-locality/midpoint/cluster.md
[one]: ../../20261211-conformal-locality/disk/one.md
[light]: ../../20261211-c4-06-exterior-response/disk/light.md
