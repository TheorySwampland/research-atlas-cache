# 只保留帽内角，仍能读到极限场的整条直扫率

使用同题[直扫](../../20261214-fixed-point-subtraction/work/sweep.md)、[接触传递](../../20261214-fixed-point-subtraction/work/transfer.md)、[直臂曲率](../../20261214-fixed-point-subtraction/work/curvature.md)和[变长第 3 节](../../20261214-fixed-point-subtraction/work/vary.md)的前件。先在**同一张原格**上作两个方向的形变。端点量子探头可以逼近接触，但每一枚先固定在内侧。这样在小角处可以用半径方向的非负导数上盖水平扫动，而无需估计接触条件互信息本身对于半径的导数。

## 删去小角的直臂量

取[两翼 (1)](wing.md)的 $\delta_v,Z_v$，直长 $v$ 是与半径之比，取 $Z_0=0$，$Z_\infty$ 为长度递增的极限。由直扫的凹性
$$
              \int_0^{\pi/2} Z_\infty(t,\theta)d\theta=y(t) .
$$
给定可测 $0\le m\le1$，定义
$$
 \begin{aligned}
  S^m(t)&=\int_0^{\pi/2}m Z_\infty\,d\theta,\qquad
  j^m_v(t)=\int_0^{\pi/2}m (Z_\infty-Z_v)\,d\theta,\\
  F^m(t;a)&=\int_0^a j^m_v(t)\,dv,\\
  d^m(t;a,b)&=F^m(t;a)+F^m(t;b)-F^m(t;a+b)
                         =\int_0^a\!\!\int m(Z_{v+b}-Z_v)\,d\theta\,dv .
 \end{aligned}                                                       \tag{1}
$$
这些量均非负。$m=1$ 时还原全部，特别 $F^1(t;a)=F_r(ra)$，$r=e^t$。一份截角量保留完全相同的有限差分，$j^m_v$ 非增至零，在 $0$ 处右连续，$F^m(t;a)\le aS^m(t)$。所以对任意 $a>0$，$a_k=2^ka$，
$$
       \sum_{k\in\mathbb Z}\frac{d^m(t;a_k,a_k)}{2a_k}=S^m(t),
       \qquad
       \sum_{k\ge0}\frac{d^m(t;a_k,a_k)}{2a_k}=F^m(t;a)/a .        \tag{2}
$$
可直接相减相邻割线。$m$ 关于方向的用法是：前帽在 $n_\theta=(\sin\theta,\cos\theta)$ 处，$0<\theta<\pi$，用 $m(\min(\theta,\pi-\theta))$，上下半圈合起来正是 (1) 中的 $Z$。有指定探头时不能先把它按上下对称。

## 有限探头的两个一阶公式

在物理尺度先取半径 $R$，以 $\mathcal T(R,s)=D_R+[0,s]e_x$ 表真实扫入区，$0\le s\le aR$。取一枚有限个开矩形的并 $P$，其闭包严格内含于左伸 $bR$ 的开臂（扣除闭中盘）。在一个小的半径开区间 $V$ 上保持这一点。格上对全部长度乘 $N$，记
$$
           A_N(R,s)=\mathbf E I_N(P:\mathcal T(R,s)).
$$
$P$ 和整条右扫有正距。在 $V$ 的内紧段上，$A_N$ 分别随 $R,s$ 非降，对任意固定的右伸上端有共同上盖，见[钉扎正距式](../../20261214-fixed-point-subtraction/work/pin.md)。这里不预先钉扎。先让 $P$ 的**物理位置不动**，在给定 $\mathcal T(R,s)$ 的其余站后，根 $p=se_x+Rn_\theta$ 与 $P$ 的条件互信息记为 $q_N(R,s,\theta)$，取有根转角平均。则
$$
 \begin{split}
   \partial_s A_N(R,s)
     &=N^2 R\int_0^\pi\sin\theta\,q_N(R,s,\theta)\,d\theta ,\\
   \partial_R A_N(R,s)
     &\ge N^2 R\int_0^\pi q_N(R,s,\theta)\,d\theta .
 \end{split}                                                        \tag{3}
$$
前式走右帽，后式固定两枚圆心，三条其余边的外扩贡献也均非负。证明可对任一坐标先在固定区间内逐站按首次进入作正链式。格胞平移去掉根的位置积分，出现所列面积元；角度上的并入同时事件为零测。两式都有绝对连续的积分版本，并不要求给出任意形变的二阶导数。

上面这份历史已经含有整个当前盘。把左边的 $P$ 扩至初始盘的完整左臂，条件不动，有
$$
        q_N(R,s,\theta)\le
       \delta_{b+s/R}(\theta)-\delta_{s/R}(\theta)                  \tag{4}
$$
右端的格半径是 $NR$。所以可按任意角权保留 (3) 第一式的相应部分。特别 $m=\mathbf1_{\theta\ge\epsilon}$，$K\Subset V$ 为紧段时，
$$
 \begin{split}
   \int_K\big[
        A_N(R,aR)-A_N(R,0)-d^m(\log(NR);a,b)\big]_+\,dR
     &\le\epsilon\int_0^{a\max K}\int_K\partial_R A_N(R,s)dR\,ds\\
     &\le C_{K,P,a}\epsilon .
 \end{split}                                                        \tag{5}
$$
去掉端角时只用了 $\sin\theta\le\epsilon$。若 $m_j$ 在每个内紧角段上一致趋一，右边相应为 $o_j(1)$，一致于 $N$。例如 $m_j(\theta)=\min(1,(\theta/\epsilon_j)^p)$，$p>0$ 固定。可先限于任一内紧角段，再送该段边缘趋零。右侧常数可随探头靠近臂的边界增大。

## 真实实现列上的下盖

设 $t_j\to\infty$，$N_j=e^{t_j}$，磁律 $Y_{t_j}\to X$。令 $m_j$ 如前，$D_X(R;a,b)=d_X(R;Ra,Rb)$。对任意正紧段 $K$，
$$
 \boxed{\quad
       \int_K [\,D_X(R;a,b)\wedge M-
              d^{m_j}(t_j+\log R;a,b)\,]_+\,dR\longrightarrow0
                 \qquad (0<M<\infty).
       \quad}                                                       \tag{6}
$$
确实固定一枚内探头，按[接触传递第 2 节](../../20261214-fixed-point-subtraction/work/transfer.md)所用的正距传递技巧，$A_N(R,0)$ 在几乎每个半径趋于相应场读数，$A_N(R,aR)$ 有场读数的下盖。前者可使探头有一小份一般的加厚，利用两个嵌套开集参数联合的连续点，后者只须取内部试验。这给出
$$
 \liminf_j [A_{N_j}(R,aR)-A_{N_j}(R,0)]
    \ge I_X(P:\mathcal T(R,aR))- I_X(P:D_R).
$$
右边为给定整盘的右臂对探头的增量，使用开片生成及补缝。也可在第一项中只用内部的盘和内部的右臂生成的代数。正距上盖下，(5) 对右边与 $d^{m_j}$ 之差的正部给局部一范数趋零。取可数的内部探头和各自的可数小区间，几乎每个 $R$ 上这些连续端增量的上确界为 $D_X(R;a,b)$，由完整条件互信息的内逼近。先在 $K$ 上取有限个带适用区间的最大值，再限高 $M$ 及单调穷尽，即得 (6)。

令 $k$ 是[固定幂](angle.md)中的双边核。若 $k*S^{m_j}(t_j)$ 有界，取任意可数长度表，用 (6) 抽出共同子列，使其上各个下盖在几乎每个 $R$ 同时成立。在表中放入固定正有理 $a$、任意正整数 $b$。于是
$$
        \liminf_j S^{m_j}(t_j+\log R)
             \ \ge\ R c_R(X)
      =\sup_{a,b>0}D_X(R;a,b)/a .
$$
用 Fatou，$R c_R$ 有所需的指数可积性。因此[临界值第 1 节](../../20261214-fixed-point-subtraction/work/turn.md)中从有限预算到净损失的全部量词照用，见[变长第 3 节](../../20261214-fixed-point-subtraction/work/vary.md)。得到
$$
 \boxed{\quad
   \liminf_j k*(S^{m_j}-x)(t_j)\ \ge\
       \int k(v)[e^v c_{e^v}(X)-i_{\sigma_v X}(2)]dv
                      \ge 0 .
       \quad}                                                       \tag{7}
$$
左侧有限只须在取下极限的子列上。若最左为零，则 $X=Q$ 是伸缩固定场。特别原格磁律离固定集有固定正距时，下极限严格为正。证明不先假设完整首斜率 $y(t_j)$ 有界。

## 截角量的饱和

在 (7) 取等的列上，$i_*=i_Q(2)=c_1(Q)$。有
$$
 \begin{split}
    \int k(v)|S^{m_j}(t_j+v)-i_*|\,dv&\longrightarrow0,\\
    d^{m_j}(t_j+v;a,b)&\longrightarrow d_Q(1;a,b),\\
    F^{m_j}(t_j+v;a)&\longrightarrow d_Q(1;a,\infty).
 \end{split}                                                        \tag{8}
$$
后两式在每个固定长度上按 $k(v)dv$ 的一范数成立。第一式用上面几乎处处下盖和负部有界，随后用总量取等。第二、三式对相等二幂伸长先在 (2) 中取有限和，结合 (6) 和连续端的二幂和等式，得到无一项有余量，且两尾一致消失。这里可以在概率测度 $k(v)dv$ 上直接作，因每个固定项有全和上盖，后者已在一范数中收敛。不同长度用 (1) 最后一式和三份 $F$。由单调凹性，紧正长度段内也有割线给的右导数上下盖。

本页恢复的是**截角后的**伸长。若还要用完整两臂的上盖，须另控 $Z_\infty-Z_v$ 在所删角段上的积分。反之，对只碰帽内紧角的开口，(3)–(5) 给了从每份内部试验出发时的完整下盖。
