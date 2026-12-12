# 一枚两点响应核和一枚应力迹核给出交换差

沿用[一次位置差 (1)–(4)](weight.md)及其输入，另用 t16x [单档奇权 (2)–(3)][odd]、[正高度奇差 (1)–(4)][current]、[标量磁范数 (1)][scalar]和[单窗判据 (1)–(5)][sign]。本页保留固定真实磁切线，不先作轨道平均。以下为条件证明。

## 结论

对实光滑紧支窗 $f,h$，先设两支撑距离为正。在同一张真面上用 $Q=M_1,M=M_2$，$k(x,y)>0$ 为 05 [条件两点核 (1)][kernel]，$S(z,y)$ 为[应力迹核 (1)](hessian.md)。记
$$
 \begin{aligned}
   J_d(f,h)=\iiint_{d\le|y-x|<2d}
          f(x)h(z)(y-x)\cdot(y-z)\,k(x,y)S(z,y)
                                      Q(dx)Q(dz)M(dy).
 \end{aligned}
$$
则有
$$
 \boxed{\begin{aligned}
       &\sum_{d\in 2^{\mathbb Z}}\|J_d(f,h)\|_{L^1(\pi)}<\infty,\\
       &E\sum_d J_d(f,h)=
            E[V(f)V(h)]
         -\tfrac14\iint f(x)h(z)\mathcal L^2 K(|x-z|)\,d^2x\,d^2z
                                  =\mathcal Z(f,h).
 \end{aligned}}                                                       \tag{1}
$$
绝对值放在**同一档的位置积分后**，不把小位置差按绝对值逐点累加。所用的对称核在 $y=z$ 上不需指定数值，$Q,M$ 均无原子。换参考时两份核各消去对应的两端梯度比。可用 (1) 计算标准二维高斯窗 $\phi$ 上的 $\mathcal Z(\phi,\phi)$，见末节。因此对每条实际切线，若此高斯窗的有号和非正，按[单窗判据][sign]即得完整 C。未证此符号。

## 一档的正高度读数

取
$$
  A_{d,t}(f)(y)=\tfrac1{2t}
       \int_{d\le|y-x|<2d}
             (y-x)f(x)B_t^x(y)\,d^2x,\qquad d\ge t>0 .
$$
最小二幂档以下另以 $d=t$ 一档计，取 $|y-x|<d_0$，$d_0$ 为首个 $\ge t$ 的二幂。以下只要用到奇权估计，中心档也适用。令
$$
       A_{d,0}(f)(y)=\int_{d\le|y-x|<2d}(y-x) f(x) k(x,y)Q(dx).
$$
由[正高度奇差](../../../20261211-ising-kac-fold/mirror/current.md#每档的极限)，每一固定二幂档的 $A_{d,t}\to A_{d,0}$ 于 $L^2(\pi M)$。二倍因子已在 $A_{d,t}$ 的定义中消去。用[一次差 (1)](weight.md)，每档
$$
  J_{d,t}=\int A_{d,t}(f)\cdot W(h)\,dM
                          \longrightarrow J_d(f,h)
                                    \qquad\text{于 }L^1(\pi).       \tag{2}
$$
这里 $J_{d,0}$ 的三位置换序合法。对固定 $d$，$k$ 有界，$x$ 积分额外乘 $C_{d,f}Q(\operatorname{supp}f)$。在[一次差稿](weight.md#恢复积分核)对 $y,z$ 近距离的估计里，以距离 $s$ 为单位后，对 $S$ 用 $\sigma_{12}$ 二次范数，另乘的 $Q(\operatorname{supp}f)$ 用原单位高矩和新单位小片质量高矩作 Hölder，仍只付 $C_{d,f,h}s^p g(s)$。分离紧片上同理。

在 $d$ 充分大时，[一次差 (4)](weight.md)也适用于只留一个环带的 $C(t,f)=2\sum_d A_{d,t}$，因为所用的是非负窗的绝对上盖。因此
$$
                 \|J_{d,t}\|_1\le C_{\epsilon,f,h}
                             d^{1/2+\epsilon} g(d)
                       \qquad(0<t\le t_0,\ d\text{ 充分大}).
                                                                    \tag{3}
$$
取 $\epsilon<\alpha-1/2$，这是统一可和的。

## 小档上的两种上盖

设 $E$ 为 $h$ 的支撑，$F$ 为 $f$ 的支撑的固定小紧邻域，两片分离。$d$ 足够小时只用 $y\in F$。取覆盖 $F$ 的边长 $d$ 方格，$D(y)$ 表含 $y$ 的一格。由[正时间磁窗 (3)–(4)](witness.md)的逐档证明，
$$
 \begin{aligned}
       |A_{d,t}(f)(y)|&\le C_f Z_D\,Q(D)/M(D),\qquad D=D(y),\\
       E\left[(1+Q(E))\sum_D Q(D) Z_D^n\right]&\le C_{f,n},
                         \qquad n<\infty .                         \tag{4}
 \end{aligned}
$$
事实上对 $B_t^x$ 的这一档只多乘 $C d/t$，正好消去原上盖中的 $t/d$。最内档按高度 $t$ 和中心盘的证明。$Z_D$ 非负，$f$ 的常数只需上确界及支撑和距离参数。

用 $S_l$ 表[核稿 (1)](hessian.md)中第一行取有限高度 $l$ 后的负条件三点核，$S_l^R$ 再将其应力的水平模板截在半径 $R$ 的大盘，中心固定原点。若 $d\le l\le1/2$ 且 $R$ 充分大，则
$$
 \begin{split}
    E\iint_{E\times F}|S-S_l^R|(z,y)
                       |A_{d,t}(f)(y)| Q(dz)M(dy)
       \le C_f\big[l(1+|\log l|)
           +d^{3/2}g(d)(1+|\log d|)+R^{1-p}\big] .
 \end{split}                                                       \tag{5}
$$
确实，[标记互换 (3)](swap.md)取 $i=j=1,q=2$，格宽 $d$。对 $S_d-S_l$ 在互换后的测度下用该二次上盖，乘子 $Z_D$ 的二次矩由 (4) 支付；$S_l-S_l^R$ 用同稿于 (3) 后的远壳上盖。对 $S-S_d$ 留在原 $\sigma_{12}$，二次代价为 $C d(1+|\log d|)$。另一份二次代价是
$$
     \left(E\left[Q(E)\sum_D
                Z_D^2 Q(D)^2/M(D)\right]\right)^{1/2}
                                \le C\sqrt d\,g(d)
$$
由[正时间稿 (7) 的证明](witness.md#读取带记录的迹)，故得 (5)。

另有一份带符号的估计。取边长 $a$、中心 $o$ 的任一小方片 $D'$，$C_0 d\le a\le1$，$C_0$ 充分大。取 $b_o=D u_{A_L^o}$，$A_L^o$ 是以 $o$ 为水平中心的归一正磁窗，$L$ 固定充分大。则存在 $\eta>0$，
$$
 \left\|\int_{D'} A_{d,t}(f)(y)b_o(y)\,M(dy)\right\|_2
          \le C a^{3/2}g(a)(d/a)^\eta
                         \|f\mathbf1_{(D')^+}\|_{L^2(d^2x)} .       \tag{6}
$$
$(D')^+$ 取固定倍加宽。对照[单档奇权 (3)][odd]，取 $d$ 为长度单位，$\tau=t/d$，新方片边长为 $a/d$，远磁尺度为 $L/d$，新面积窗 $f_d(x')=d^2 f(d x')$。使用的奇权是 $v_i\mathbf1_{1\le |v|<2}$，中心档用高度一及半径至多二的圆盘。两份梯度和标记的配对换元后，再除 $2t$ 并乘位置差，共给 $g(d)/(2t)$。原稿 (3) 右端开平方得
$$
    C \tau(a/L)^{3/2}\frac{g(a)}{g(d)}
                     (a/d)^{-\eta} d\,
                       \|f\mathbf1_{(D')^+}\|_2.
$$
两式相乘即 (6)。此处单取 $A_{d,t}$ 的二次范数会丢失奇权消去。

## 截断核的空间近似

在 $E\times F$ 上，$S_l^R(z,y)$ 按 $y$ 有确定的 Hölder 模。具体有一致 $\gamma>0$ 和有限 $N$，对每个上述 $D'$ 有
$$
      \sup_{z\in E}
          \|S_l^R(z,\,\cdot\,)/b_o(\,\cdot\,)\|_{C^\gamma(D')}
                                  \le C(R/l)^N                      \tag{7}
$$
只取碰到 $F$ 的格片，稍加宽 $F$ 仍离 $E$ 正距。这里 $b_o$ 和倒数有一致上盖，且 $b_o$ 有一致 Hölder 模，因 $L$ 固定，片心限紧集。说明 (7) 中只需多项式费用。把高度 $l$ 的应力在距底面 $c l$ 以上取小壳代表，带截断二次模板的上确界至多 $C R^4 l^{-3}$。按[两点核联合极限][kernel]的证明，在两处各取半宽 $c' l$ 的半盒，低根先投到各自侧顶壁，减常数。其振幅除以各自参考分母至多 $C l^{-N_1}$，这是从 $c'l$ 高度至固定尺度的逐倍清洁比较，所用步数为 $O(1+|\log l|)$。另一端投影后，在 $y$ 半盒上按[相对梯度 (2)][rank]作位置比值比较，片内位移 $u\ll l$ 付 $C(u/l)^\gamma$ 乘上述上盖，较大位移只用上确界即可。这正是 (7)。

置
$$
     Y(y)=\int h(z)(y-z) S_l^R(z,y)\,Q(dz).
$$
在 (2) 的 $J_{d,t}$ 中换 $W(h)$ 为 $Y$，一次代价由 (5) 给出。再把 $Y/b_o$ 在每一格用片心值代替，误差上盖为 $C_{f,h}(R/l)^N a^\gamma$。用的是 (7) 和
$$
            E\big[Q(E)\int_F |A_{d,t}(f)|dM\big]\le C_f
$$
由 (4)，不在此处按方片的二次范数求和。主项用 (6) 和 $Q(E)$ 的二次矩，再按方片作 Cauchy，总上盖
$$
        C_{f,h} (R/l)^N a^{1/2}g(a)(d/a)^\eta .                    \tag{8}
$$
可取整张网格上完整的方片，因为 $A_{d,t}$ 在 $F$ 的边缘已为零。先取 $a=d^\epsilon$，$\epsilon>0$ 充分小，使 $a^\gamma$ 和 $a^{1/2}g(a)(d/a)^\eta$ 都以某一正幂下降。再取 $l=d^\delta,\ R\asymp d^{-\delta}$，$\delta>0$ 充分小。由 (5)、(8) 可得
$$
             \|J_{d,t}\|_1\le C_{f,h}d^\sigma
                           \qquad(\sigma>0,\ t\le d\ll1).          \tag{9}
$$
合 (2)、(3)，可在[一次差 (1)](weight.md)逐档取极限，中心档自身消失。得到 (1)。

## 高斯窗的同一判据

任取二幂网格，把 $(x,z)$ 的对角外分成一列方片对，边长 $r$ 相等，距离介于 $r$ 和 $C r$。可从包含两点的互不相邻的最大尺度双片开始。对每对用 (1)。将 $r$ 取为长度单位并重作参考，三位置读数的总因子为 $r^4g(r)^2$。这来自位置二次积、$S$ 的一次因子、两份 $Q$ 和一份 $M$。在单位的分离片对，(2)–(9) 的一次范数和只需两窗的上确界乘积，故也适用于指标截断的窗。传递时先取同上界的光滑逼近，每个固定档用三位置的绝对一次可积和收敛，位置边线是零测集。左边按 t16x [标量上盖][scalar]传递。

具体取标准二维高斯密度 $\phi$。尺度 $r\le1$ 的两片上确界乘积对片对求和至多 $C r^{-2}$，$r>1$ 时为 $O_N(r^{-N})$。所以对 $r,d$ 两份档的期望绝对值之和有限，且
$$
       \boxed{\qquad
        \sum_{r}\sum_{I,J}\sum_d E J_d(\phi\mathbf1_I,\phi\mathbf1_J)
                               =\mathcal Z(\phi,\phi).
                 \qquad}                                         \tag{10}
$$
这里第二个和只取上述分解中尺度 $r$ 的有序片对。核对没有遗漏对角项。到宽度 $r$ 停止，未分部分为相邻或相同片。每一对的 $V,V$ 配对和 $\mathcal L^2K$ 积分都以 $C r^4g(r)^2$ 乘两片窗上界的积控制，前者用标量上盖，后者用 $|\mathcal L^2K|\le C K$。对这些片求和趋零。大尺度端先取有限网格框或用高斯尾直接取极限。因此 (10) 确为弱交换式要求的那枚数。本文未确定正核 $k$、有号核 $S$ 和三角形角因子的共同符号。

[odd]: ../../../20261211-ising-kac-fold/mirror/odd.md
[current]: ../../../20261211-ising-kac-fold/mirror/current.md
[scalar]: ../../../20261211-ising-kac-fold/generator/scalar.md
[sign]: ../../../20261211-ising-kac-fold/generator/commutator.md
[kernel]: ../../../20261211-ising-c4-05/energy/kernel.md
[rank]: ../../../20261211-ising-c4-05/energy/rank.md
