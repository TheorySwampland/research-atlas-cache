# 固定荷密度下真实缩小的接触叶

本端 ising-09，Lacia。候选推导。接[接触叶 (1)–(6)](pulse.md)、[局部方向 (7)](ladder.md#从增量到全变差)与 01 端[双窗磁标 (2)][marker]。本页每层重新选取剂量，换得**同一个正荷门槛**、实际支撑直径和荷均下降，以及每一代的条件法向近似。与[同方向接续](restart.md)不同，此处没有沿一条固定方向的总位移估计，层数先给定再使原余量足够小。

## 结论

场对、两类近端法向 $\alpha$ 与 $\delta$ 沿用[低剂量分解](ladder.md#量词)的全部条件。特别要求 01 端总质量谱端场对和同窗三次一致严格差。给定 $0<d\le d_0$，取[接触叶稿](pulse.md#结论)的 $\Theta_1,\Theta$。给定固定整数 $N$、$L>2$ 及任意 $\varepsilon>0$。对充分小的 $\delta$，存在一棵有限概率树，根为 $u_0=f$、$\xi_0=\alpha/\alpha(1)$。每条路径共 $N$ 步，以下只写该路径上的变量。每枚第 $i$ 代节点含一份矩形 $D_i$、其中非零窗 $u_i\le u_{i-1}$、实际源 $y_i,z_i$，并有
$$
 \begin{aligned}
   &z_i=(1-t_i)u_i,\qquad
       (1-\varepsilon)u_i\le y_i,z_i\le(1+\varepsilon)u_i,\qquad
                   0<t_1<\cdots<t_N<\varepsilon,\\
   &F_Z(y_i),F_W(z_i)<1,\qquad
          y_{i+1}\ \text{不要求小于 }y_i,\qquad
                          z_{i+1}\le\min(y_i,z_i),\\
   &1-F_Z(u_i)\le\varepsilon,\qquad
     q_i=J_Z(y_i),\quad w_i=J_W(z_i),\qquad
     A_i=DJ_Z(y_i)[y_i]/q_i\ge1/\varepsilon .
 \end{aligned}
$$
其中 $t_i$ 对同一代所有节点相同。记 $r_i$ 为矩形长边，$s(u)$ 为本质支撑直径，$m_i=|u_i|$。在每条路径的每个节点，
$$
 \boxed{\begin{gathered}
       c d\le g(r_i)q_i\le C d,\qquad
          0\le\Theta w_i-q_i\le C d^2 q_i,\qquad
                       q_i>\Theta_1 w_i ,\\
       J_Z(a y_i)\le\Theta J_W(a z_i)\qquad(0\le a(x)\le1),\\
       r_i\le s(u_{i-1})/L,\qquad
                 m_i+q_i+w_i\le m_{i-1}/L .
 \end{gathered}}                                                     \tag{1}
$$
同一层的不同节点来自不同的方向试验，允许矩形重叠。式中 $c,C$ 是[接触叶稿](pulse.md)的共同常数，与 $N,L,\varepsilon$ 无关。可先增大所要求的 $L$，从而让 $q_i,w_i$ 也逐步按任意预定比例下降，因为 $q_{i-1},w_{i-1}\gtrsim m_{i-1}$。

记节点的导数概率为 $\xi_i(h)=DJ_Z(y_i)[h y_i]/DJ_Z(y_i)[y_i]$。对每个非末节点，下一代的条件平均满足
$$
  \boxed{\qquad
       \left\|\mathbb E[\xi_{i+1}\mid\text{当前节点}]-\xi_i
                                      \right\|_{\rm TV}
                        \le\varepsilon/N .
  \qquad}                                                          \tag{2}
$$
于是每一代的平均与 $\xi_0$ 距离均不超过 $\varepsilon$。还能按原概率选完整路径，最后再按 $\xi_N$ 取点 $x$。其边际距离 $\xi_0$ 至多 $\varepsilon$，且 $x$ 同时在所有 $u_i$ 的闭支撑上。特别所有层在同一枚 $W$ 源 $z_1$ 内均有
$$
                   g(r_i)J_W(z_1|_{Q_{r_i}(x)})\ge c' d .           \tag{3}
$$
这里用的是每个 $z_i$ 自己在 (1) 有下盖。并非同一枚小支撑窗在多枚空环上重复计荷。

## 两步局部选取

先给一个以极限方式读取的单步结论。当前窗为 $u$，$F_W(u)\le1$，当前概率 $\xi$ 满足下列条件之一。

* 它是根上两类法向之一经总量归一，$\delta\to0$。
* 有 $y$ 与 $u$ 满足 $(1-o(1))u\le y\le(1+o(1))u$、$F_Z(y)<1$，且 $\xi(h)=DJ_Z(y)[h y]/DJ_Z(y)[y]$，$A=DJ_Z(y)[y]/J_Z(y)\to\infty$。

那么对任意固定 $K\ge1$，以连续性选 $R>0$ 使 $g(R)|u|=K$。可将 $\xi$ 在全变差下近似成有限概率混合，各项 $\beta$ 均为某个 $v=u|_{Q_R(x)}$ 的甲类近支撑，经总量归一，所需甲类余量一致趋零。

具体地，第二类条件下对 $0\le H\le1$，将 $y$ 按 $Hy$ 和 $(1-H)y$ 分成两块，用[双窗磁标 (2)][marker]。以 $T,m$ 表矩阵及标向量，以 $P$ 表第一块投影。取 $w=(I-T)^{-1}m$，则
$$
      \frac{\|Pw\|^2}{\|w\|^2}=\xi(H),\qquad
      \frac{\langle w,Tw\rangle}{\|w\|^2}=1-1/A .
$$
按[软化根变分稿](normal.md#软化根的一个选择)的 Rayleigh 商和磨光传递，对固定 $0<\lambda<1$，
$$
           1-1/A\le F_Z((1+\lambda H)y)
                  \left(1-\frac{\lambda}{1+\lambda}\xi(H)\right).
$$
以 $(1+o(1))F_Z((1+\lambda H)u)$ 上盖首因子，按 01 端[正方向增量 (1)][label]，后者在 $\lambda\downarrow0$ 时至多为
$$
              1+\lambda\left(\sup_x F_Z(H u|_{Q_R(x)})
                                       +o_{\lambda\downarrow0;K}(1)\right).
$$
先送当前近似误差和 $1/A$ 到零，再送 $\lambda\downarrow0$，得到
$$
           \xi(H)\le\sup_x F_Z(H u|_{Q_R(x)})+o(1) .                \tag{4}
$$
第一类条件用[局部方向 (7)](ladder.md#从增量到全变差)直接给 (4)。上盖对 $H$ 一致。

在 $L^1(u)$ 里，对任意实 $|w_0|\le1$，(4) 取 $H=(2+w_0)/3$。每个局部首根读数由正支撑泛函给出，作用到底窗 $v$ 上的总量不超过一。按[全变差分离](ladder.md#从增量到全变差)同一证明，先近似为这些泛函的有限凸组合，删去总量不够接近一的项，重新归一。得到单步结论。这一步只控制当前任意固定 $K$，没有调用随 $K$ 一致的误差速度。

## 使下一枚叶严格变小

现先给定下一代要用的 $0<t<1/2$，置 $s=2\sqrt t$，要求 $t$ 足够小。可令上节中的甲类余量小于 $t$。对每个 $v$ 用[接触叶 (1)–(2)](pulse.md)，以 $u'$ 表选出的叶窗，长边 $r'$，实际 $W$ 源为 $z'=(1-t)u'$，其荷为 $w'$。这里 $t$ 的大小先保证接触叶稿的全部小量条件。得到的下一层概率混合与当前 $\xi$ 的误差至多为上节误差加 $C\sqrt t$。每个入选项均有
$$
      e^{-3s}z'\le y'\le e^{3s}z',\qquad
                 A'\ge c_4/s,\qquad 1-F_Z(u')\le C_4 s .
$$
最后两项用[方向割线 (4)–(5)](pulse.md#读出叶上的方向)，选混合时只用这些方向给出的叶。由球质量上盖、单腿正分式及 $g(R)|u|=K$，
$$
             |u'|\le |v|\le C |u|/K,\qquad
                    w'\le C |u'|/t\le C |u|/(Kt).
$$
同时 $q'\le\Theta w'$，$g(r')w'\ge c d$。因为 $g(s(u)) |u|\le C$，所以
$$
                   \frac{g(r')}{g(s(u))}\ge c_5 d K t .
$$
在给定 $t,L,d$ 后取 $K$ 足够大，滑动幂强迫 $r'\le s(u)/L$，并得 $|u'|+q'+w'\le |u|/L$。因此即使 $D'$ 的实际源只占它的一小块，也已比上一枚**真实支撑**小一个固定倍数。

## 取参次序

从第 $N$ 代向上定参数。先以 $t_N$ 使 $s_N=2\sqrt{t_N}$ 足够小，付清所有单叶上盖及 $C\sqrt{t_N}\le\varepsilon/(2N)$，再定对应 $K_N$。上节与单步结论给当前输入的一个共同精度门槛，使局部混合误差至多 $\varepsilon/(2N)$、局部甲类余量小于 $t_N$。它只依赖已定输入。用第 $N-1$ 代的 $t_{N-1}$ 足够小，确保第 $N-1$ 代所有叶的 $1/A$ 和相对剂量误差在该门槛以内，并要求
$$
         (1-t_{N-1})e^{-3s_{N-1}}\ge1-t_N .
$$
这保证 $z_N\le\min(y_{N-1},z_{N-1})$。逐代重复，先定每一代的 $t_i$，再定 $K_i$ 和上一代的精度门槛。最后取原 $\delta$ 足够小。所有混合逐节点进行，对每层由条件权相加，故没有依赖节点数的精度要求。得到 (1)–(3)。

本页没有给出 $\delta$ 关于 $N$ 的显式速度，也未限制每个母窗为维持各条子路径所需的总磁荷。虽然共同点和逐层两侧荷的规模已经控制，仍可能有大量磁荷来自所选更小源以外的部分。

[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
[label]: ../../20261211-c4-01-dilation-order/walk/label.md
