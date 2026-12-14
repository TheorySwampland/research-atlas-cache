# 平行条带的单位长度互信息沿每一列真实格距收敛

接[切口前置测量 (1)–(5)](pin.md)、[原格圆盘直扫 (1)–(2)](sweep.md)、[平面正距传递 (1)][limit]与[条带率 (1)–(7)][light]。本篇补上最后一稿 (7) 所缺的反向。采用这些纸面结果各自的候选前件，独立于本次所有扫盘对偶和光锥结论。

用 $i_{\rm lat}$ 记[直扫](sweep.md)中已按格胞平移和转角平均的 $p(\infty)-p(w)$。若以 $N$ 个格距为长度单位的磁律沿某列 $N\to\infty$ 趋于实际场 $X$，则
$$
 \boxed{\qquad
          N i_{\rm lat}(N r_N)\longrightarrow i_X(r),
                  \qquad r_N\to r>0 .
       \qquad}                                                       \tag{1}
$$
允许实数 $N$。这里 $i_X$ 取完整实际磁网的单位长度率。没有假定整条无限楔的互信息有限。

## 1　格距固定时的深度误差

用 $J_{\rm lat}(D,L;w)$ 表同向长 $L$、深 $D$、相距 $w$ 的一对矩形的平均互信息。取 $D\ge w\ge d_0$，则
$$
     \left|i_{\rm lat}(w)-
                 \lim_{L\to\infty}L^{-1}J_{\rm lat}(D,L;w)\right|
                       \le C/D .                                   \tag{2}
$$
确实[条带率第 4 节][light]的矩形纯态恒等式，在同一份随机平移和转角上逐样本成立。设 $A,G,B$ 为两端及中间带，$K$ 为其并，纯性给
$$
 I(A:B)=S(A)+S(B)-S(K)-S(G)+I(G:K^c).
$$
将 $G$ 的长向两端各退 $D$，余部与外界有 $D$ 缓冲。由[前置测量 (1)](pin.md)每单位长度费用上极限至多 $C/D$，退掉部分固定 $D,w$ 后按站数支付，不影响极限。故率等于 $2p(D)-p(2D+w)-p(w)+O(1/D)$。由[原格条带](sweep.md)的阶界得 (2)。存在性沿用[条带拼接第 2 节][light]，对转角和平移平均时在同一网格上作拼接，平移后各块期望相同，误差一致。

## 2　上盖

固定 $0<\theta<1/8$ 和大 $K>64$，取
$$
            w=N r_N,\qquad G=\sqrt K\,w,\quad
                  L=K w,\qquad d=\theta w .
$$
在[前置测量 (4)](pin.md)先取平均，令周期数 $n\to\infty$，使用 (2)。由于每块连同其两端记录只需补到同一矩形，
$$
  N i_{\rm lat}(w)
       \le\frac{N}{L} J_{\rm lat}(G+2d,L+G+2d;w-2d)
                          +\frac{C}{r_N\theta\sqrt K}.             \tag{3}
$$
不需要在测量次数和格距间选取对角列。此时 $K,\theta$ 尚固定，右侧是单个有界物理窗口。

沿所取实际列令 $N\to\infty$。对任一 $0<\xi<r(1-2\theta)/4$，由[正距传递 (1)][limit]对极限矩形再加厚 $\xi$，得
$$
 \begin{aligned}
   \limsup_N N i_{\rm lat}(N r_N)
        \le{}&\frac{1}{Kr}J_X\big((\sqrt K+2\theta)r+2\xi,\,
                      (K+\sqrt K+2\theta)r+2\xi;\
                          (1-2\theta)r-2\xi\big)\\
             &+\frac{C}{r\theta\sqrt K}.
 \end{aligned}
$$
这里允许用包含闭邻域的略大矩形。任意转角时先以内外直角多边形近似旋转后的矩形，对相同物理余量应用该稿。紧性可抽转角极限，格胞误差趋零。由旋转协变和固定 $K,\theta$ 的分离上盖，平均不改变结论。若 $N$ 不是整数，只须用最近整数的物理长度单位及趋一的倍率。

先送 $K\to\infty$，深度趋无穷且为横长的平方根阶。[条带率 (1)][light]及其对角推广给上盖 $i_X((1-2\theta)r-2\xi)$。再送 $\xi,\theta\downarrow0$，该稿 (2) 的对数凸性给连续性，故上界为 $i_X(r)$。下界已由该稿 (5)、(7) 的分离小块拼接，同样可先给小块留固定正余量，统一处理 $r_N\to r$ 和转角。证明 (1)。

## 3　率对真实切线连续

若 $X_j\to X$ 为实际切线且 $r_j\to r>0$，每个 $X_j$ 可在其原格列上依 (1) 选一个足够大的长度 $N_j>j$，使磁律距 $X_j$ 小于 $1/j$，且
$$
             |N_j i_{\rm lat}(N_j r_j)-i_{X_j}(r_j)|<1/j .
$$
原格对角列仍趋于 $X$，由 (1) 再用一次即得 $i_{X_j}(r_j)\to i_X(r)$。紧性给任意固定正紧间距段上的一致性。原格轨道闭包上可以取任一连续延拓来计算晚期平均，延拓与 $N i_{\rm lat}(Nr)$ 在全体充分大的 $N$ 上差趋零，否则抽列违反 (1)。

[limit]: ../../20261211-ising-c4-07-radial-comparison/cone/limit.md
[light]: ../../20261213-bridge-entropy/work/light.md
