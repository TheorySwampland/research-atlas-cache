# 锐时面磁窗的三分之一次幂能量界

沿用[锐时磁乘法 (1)–(5)](../modular/energy.md)的候选前提。另用[面压强 (2)–(3)](../generator/pressure.md)的固定染色及 t16v [片迹分离赔率](../../20261211-tangent-uniqueness/fk/subplane.md)。工作在单位轴距二点为一的实际切线中，常数一致。$D$ 为普通物理能量，$P_L=\mathbf1_{D\le L}$。真面记录为 $\xi$，面磁乘法 $M(h)$。取平面窗半范数 $p(h)=\sup_x(1+|x|)^4|h(x)|$，取 $1/2<\alpha\le\beta<3/4$ 为滑动幂。

## 结论

有
$$
 \boxed{\qquad
        \|M(h)P_L\|
          \le C p(h)\,g_X(L^{-1/3})\le C' p(h)L^{\beta/3},
                   \qquad L\ge1 .
 \qquad}                                                            \tag{1}
$$
对时空 Schwartz 涂抹 $B=\phi(F)$ 和其伴随，有
$$
       \|B P_L\|+\|B^*P_L\|
                      \le C L^{\beta/3}\int p(F(t,\cdot))\,dt .       \tag{2}
$$
同样适用于将空间原点移到任一固定位置后按新原点计算半范数。由于 $\beta/3<1/4$，磁窗的能量指数可选为严格低于四分之一。这里是涂抹场，点型保留原来的指数。

## 给出一张面后的尾

先限制 $h$ 支在单位方片且 $|h|\le1$，分实虚后可取实。令 $G_s$ 为距原面 $s$ 的整面资料，$0<s\le1$。对每一枚边长 $a\asymp s$ 的小方片 $Q$，$a$ 取足够小的固定倍数，记 $U_Q=\xi(h\mathbf1_Q)$。未给高面时按磁矩的 Wick 上盖，有
$$
       E e^{\pm u U_Q}\le \exp(C u^2 s^4 g_X(s)^2).
$$
确实二点在片内的双重积分至多 $C s^4 g_X(s)^2$，有号测试先取绝对值。面窗可先平滑再在相同方差界下取极限。

分成固定数目 $k$ 种颜色，使每一色中任意一片距同色余片至少为其直径的大固定倍数。也取 $a$ 使 $s$ 够这份间隔。给定同色余片与 $G_s$，每片的条件密度对原边际有常数上盖，因整组资料与这片隔开。无限面可先用有限开片的递增穷竭，条件鞅传递。逐片使用该界，每色至多 $C s^{-2}$ 片。对颜色用条件 Hölder，取 $u=1/(s^2g_X(s))$，得
$$
           E\big[e^{u|\xi(h)|}\mid G_s\big]
                     \le 2\exp(C_0 s^{-2}) .                        \tag{3}
$$
在每一色的实际强度为 $ku$，$k$ 只进入 $C_0$。因此对 $B$ 充分大，
$$
  E\left[|\xi(h)|^2\mathbf1_{\{|\xi(h)|>B g_X(s)\}}\mid G_s\right]
         \le C g_X(s)^2 \exp\!\big((C_0-B/2)s^{-2}\big).
                                                                    \tag{4}
$$
这里只用了 $w^2\le C u^{-2}e^{u|w|/2}$。

## 选择真正的时间宽度

对任一单位向量 $\psi=P_L\psi$，置 $v=e^{s D}\psi$，则 $\psi$ 在真面是 $v(G_s)$ 的条件期望，$\|v\|\le e^{sL}$。将 $M(h)$ 按 (4) 的事件分成普通部分与大值部分。普通部分的范数平方至多 $B^2 g_X(s)^2$。大值部分先以条件 Cauchy 控制 $|\psi|^2$，再给定高面，得到
$$
       \|M(h)\psi\|^2\le
        g_X(s)^2\big[B^2+C\exp(2s L+(C_0-B/2)s^{-2})\big].
$$
取 $s=L^{-1/3}$，再取 $B>2(C_0+2)$ 得 (1)。关键是只有大值部分承担换回 $v$ 的指数。对一般 $h$ 按单位网格分片，用上确界级数可和得到所列半范数。实时间平移保持 $P_L$，故逐时刻积分给 (2)。

## 磁探测器

在普通三维时空中取一枚 Schwartz 磁算子 $B=\phi(F)$，设转移动量在固定紧集上，沿某个固定正类时方向的能量 $D'$ 至少降低 $\delta>0$。记 $B(x)$ 为其沿一条空间坐标轴平移 $x$。则
$$
 \boxed{\quad
   \int_{\mathbb R}\|B(x)w\|^2 dx
              \le C L^{1+2\beta/3}\|w\|^2,\qquad
        w=\mathbf1_{\{D'\le L\}}w,\quad L\ge1 .
       \quad}                                                       \tag{5}
$$
常数只用 $\delta$、标架和固定有限个 Schwartz 半范数。先在 $\widetilde P_L=\mathbf1_{\{D'\le L\}}$ 上，按 (2) 有
$$
      \|\widetilde P_L[B(x)^*,B(y)]\widetilde P_L\|
           \le C_N L^{2\beta/3}(1+|x-y|)^{-N}.
$$
大距离时把两测试各限在自身中心附近半径 $|x-y|/8$ 的小菱形，两局部项严格类空。任一尾按相应中心用 (2)，每端至多付一次 $L^{\beta/3}$。小距离直接用 (2)。两能量在正谱上可比。

使用 07 [探测器 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/metric/detector.md)的一维版本。具体地取有限区间 $I$，$T=\int_I B(x)^*B(x)\,dx$，$C_L=\|\widetilde P_L T\widetilde P_L\|$。对带中单位向量 $w$ 写 $J=\langle w,Tw\rangle$。由转移紧支，在 $J^2\le\|Tw\|^2$ 中可交换两枚中间因子。交换子项上的两槽 $B(x)w,B(y)w$ 仍在该带，卷积界给 $C L^{2\beta/3}J$。正常序项由 Cauchy 及交换 $x,y$ 至多为 $C_{L-\delta}J$。故 $C_L\le C L^{2\beta/3}+C_{L-\delta}$，$L<1$ 时以 $1+L$ 代 $L$，从 $L<\delta$ 时为零起算，得 (5)。该上盖不依赖 $I$，最后穷尽。此处 $\delta$ 在新标架中固定，勿将依赖 $\delta^{-1}$ 的费用再计一次。
