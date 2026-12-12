# 大荷并存须在整段剂量上避开磁标方向

ising-04，Lacia。沿用[沿程亏量](loss.md)、01 [双窗单标 (1)–(2)][marker] 与[虚协方差 (1)][inter]的候选前提。本页不设谱隙，不要求支撑分离或任意一份谱测度的原子占比。所有比较在一枚实际三维临界磁切线的任意正单位下，场和单位均可随列变化。

## 一段上的必要条件

两枚非零非负光滑紧支窗 $a,b$ 都在半径 $R$ 的同一盒内。设 $F(a+b)<1$，$p=1/g_R$，沿一列有
$$
                 J(a)/p\to\infty,\qquad J(b)\ge2p .
$$
沿用[单标](mark.md)的矩阵记号 $D,E,Q,b_a,b_b$，一张表选任一份同时实现两窗配分和远磁荷的表示。这里 $Q$ 表交叉块。对 $0<t,s\le1$ 写
$$
 \begin{aligned}
    V&=(s^{-1}I-E)^{-1},\qquad A=D+QVQ^*,\qquad
    U=(t^{-1}I-A)^{-1},\\
    c&=b_a+QV b_b,\qquad \xi=U^{1/2}c,\qquad B=V Q^*U^{1/2}.
 \end{aligned}
$$
$\xi$ 是第二胞固定后第一胞的磁标向量。存在 $s$、$X$ 及 $t$ 的区间 $I$ 使
$$
 \begin{gathered}
      p\le J(sb)\le2p,\qquad
      x(t)=\log[J(ta+sb)/p],\qquad X=x(1)\to\infty,\\
      x(I)\subset[X/2,X],\qquad |x(I)|\ge c_0 X^{1/3},\\
 \boxed{\qquad
      \sup_{t\in I}
       \frac{\|B\xi\|^2}{\|B\|_{\rm HS}^2\,\|\xi\|^2}
                               \le C X^{-1/3}.
       \qquad}                                                      \tag{1}
 \end{gathered}
$$
可把第二胞的 $[1,2]$ 换成任何给定的 $[z_0,z_1]\Subset(0,\infty)$，假设 $J(b)\ge z_1p$，常数另依赖这两端。$s,I$ 的选择不依赖矩阵表示。下文还给出 (1) 对端点谱滤波的稳定性。这条限制与[近簇的饱和](mark.md)处在不同探测区间，不能接成直接矛盾。

## 沿每条剂量曲线的纯标量约束

置 $s=s(z)$ 使 $J(sb)=pz$，$1\le z\le2$，$s'=p/J_b(sb)$。暂记 $J=J(ta+sb)$，设
$$
  x=\log(J/p),\quad
  W=\partial_z x=s' J_b/J,\qquad
  N=s'\,[q_b(ta+sb)-q_b(sb)],\qquad q_b=-D_b\log M .
$$
偏导 $\partial_z$ 固定 $t$。定 $z$ 后以 $x$ 为自变量，起点 $x_0=\log z$，$W(x_0)=1/z$，$N(x_0)=0$。由[沿程式 (2)](loss.md)和[虚协方差 (1)][inter]，
$$
   W_x\ge-W,\qquad
   N_x=s' J \Gamma_{ab}/J_a\ge c W,\qquad
   N(x)\ge c_1\quad(x\ge x_0+1).
                                                                    \tag{2}
$$
后一个下盖把第一式积分一单位长度即得。所用 $N$ 只读第二胞的交叉响应，未加入第二胞自己的任一阶矩。再由[沿程稿](loss.md)的选点可取 $z$ 使
$$
                    W(X)\le(1+X)^2,\qquad X=x(1).
$$
以下固定这份 $z$。令 $m=\lfloor X^{1/3}\rfloor$，当 $X$ 足够大时必有长为 $m$ 的闭子区间 $I_x\subset[X/2,X]$，使
$$
            \boxed{\qquad
                     \sup_{x\in I_x} W(x)/N(x)\le C/m .
                   \qquad}                                        \tag{3}
$$
若 $N(X-m)\ge e^{2m}$，最后一段长 $m$ 的区间内 $W\le e^m(1+X)^2$，已经足够。否则在 $[X/2,X-m-1]$ 放置相隔一单位的长 $m$ 区间，枚数至少 $c m^2$。若某段内有一点 $x$ 使 $W(x)/N(x)>K/m$，则
$$
                    N(x+1)\ge(1+cK/m)N(x)
$$
由 (2) 成立。各段取得的这些单位区间内部不交，而 $\log N$ 合计至多增加 $2m+O(1)$。先固定足够大的 $K$ 再取大 $m$，不可能每段都有这样一点。得 (3)。此步的标量结论也适用于有界紧支体窗及原格。

## Schur 补把交叉导数写成平方

固定 $t,s$，由[单标矩阵][marker]消去第二块，
$$
       J-J(sb)=\|\xi\|^2,\qquad
       s^2 J_b=\|Vb_b+B\xi\|^2,\qquad
       s^2 J_b(sb)=\|V b_b\|^2.
$$
第二式对整个正定逆矩阵求 $s$ 导数，读出解向量的第二分量。另有
$$
               s^2 N/s'=\|B\|_{\rm HS}^2 .                         \tag{4}
$$
具体地，配分比为 $\det(I-V^{1/2}Q^*(t^{-1}I-D)^{-1}Q V^{1/2})$。取负对数的 $s$ 导数，就是整个逆矩阵的第二对角块减去 $V$ 后的迹再除以 $s^2$。该差恰为 $VQ^*UQV=BB^*$。可先作有限维压缩，因正定余量逐试验固定、$Q$ 为 Hilbert–Schmidt，等式按迹范数传递。总配分的正则化线性项在配分比内已相消。

因此对 $x\ge X/2$，
$$
 \frac{\|B\xi\|^2}{\|B\|_{\rm HS}^2\|\xi\|^2}
       \le\frac{2(s' J_b+s' J_b(sb))}{N(J-J(sb))}
       =\frac{2(W+e^{-x})}{N(1-z e^{-x})}.
$$
取 $I=x^{-1}(I_x)$，用 (2)–(3) 即得 (1)。这里 $W$ 已含 $s'$，$J_b$ 是对原始 $b$ 所作的微分。阶数由区间长度与上盖同时选择，未优化。

## 可再筛选实际谱带

取 $t\in I$ 使 $x(t)$ 至少超过 $x(I)$ 的左端两单位。置
$$
      T=(t^{-1}-1)U,\qquad 0\le T\le I_{\rm op}
$$
因 $I_{\rm op}-A$ 正定。$I_{\rm op}$ 表恒等算子。对每枚固定连续函数 $\varphi$ 于 $[0,1]$，一致有
$$
 \boxed{\qquad
     \frac{\|B\varphi(T)\xi\|}{\|B\|_{\rm HS}\|\xi\|}
                                  \longrightarrow0 .
         \qquad}                                                   \tag{5}
$$
事实上换为 $t'^{-1}=t^{-1}+\theta(t^{-1}-1)$，$0\le\theta\le1$，则 $U'=U(I_{\rm op}+\theta T)^{-1}$。第一块磁荷至多折半，即 $J(ta+sb)/2\le J(t'a+sb)\le J(ta+sb)$，故 $t'\in I$。两个范数 $\|B'\|_{\rm HS},\|\xi'\|$ 都不超过原值，且
$$
                   B'\xi'=B(I_{\rm op}+\theta T)^{-1}\xi .
$$
由 (1) 即得 (5) 对这些分式的结论。它们的有限线性组合在一致范数下稠密，可在 $\theta=0$ 处作有限前差得到全部幂，再作多项式逼近。余项以 $\|B\|_{\rm op}\le\|B\|_{\rm HS}$ 控制。若某端带在上述相对谱中与其余值保持固定距离，则可以固定连续截断单独读取该带。不能用 (5) 分开距离趋零且没有共同截断的两枚谱点。

例如，在这些剂量下取一枚重数一的孤立谱点，若相对谱上统一孤立，单位向量为 $e$，则
$$
   \frac{|\langle e,\xi\rangle|^2}{\|\xi\|^2}
        \frac{\|Be\|^2}{\|B\|_{\rm HS}^2}\longrightarrow0 .
$$
对移动的孤立谱点可先取其位置的收敛子列。密集谱仍可能在向量上抵消，或跨块平方与磁标方向分布于不同宽度。现阶段未得到反向重叠下盖。

[inter]: ../../20261211-c4-01-dilation-order/covariance/interaction.md
[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
