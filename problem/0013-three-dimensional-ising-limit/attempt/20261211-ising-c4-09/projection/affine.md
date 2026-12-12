# 改动外尾时，内外配分比对孔心磁化渐近仿射

Lacia，ising-max-09。候选。接[磁荷分式 (1)–(5)](fraction.md)（22b592ae）、[同一外表 (1)–(3)](outward.md)（a4314b34）、[同一内表 (1)](interior.md)（7aa77c7b）、[阈值的微分式 (2)](threshold.md)（43add4d1）、[中距试验 (4)](toll.md)（e070240c）及其所用面上导数。这里允许孔心磁化的改变量有固定正下盖。不要求整窗、外表的第二根余量。

## 主张

按磁荷分式 (1) 的全部条件及单位。$0\le k_0\le k_1=k$，两外表在 $Q_R(o)$ 内相同，$R\to\infty$。写 $N_l=h_o(l)$，$l$ 为 $k_0,k_1$ 或中间的任一下表 $k_0\le l\le k_1$，
$$
 \begin{aligned}
      S_l(t)&=\frac{M(t h+l)}{M(t h)M(l)},\\
      V_l(t)&=-D_\infty^l S_l(t)/N_l
             =S_l(t)\frac{J(t h+l)-J(l)}{N_l},
                    \qquad \Delta=q_o(k_1)-q_o(k_0).
 \end{aligned}
$$
在恰根处 $V$ 按前式读。则在 $0\le t\le1$ 上，
$$
    \boxed{\begin{aligned}
      S_{k_0}(t)-S_{k_1}(t)&=\Delta[V_{k_0}(t)+o(1)],\\
      V_{k_1}(t)&=V_{k_0}(t)+o(1).
    \end{aligned}}                                                 \tag{1}
$$
两式都可取任意固定阶的 $t$ 导数，余项只读模型、分式条件的常数、导数阶及分离倍率。首式误差相对于 $\Delta$，未要求 $\Delta$ 有下盖。

特别，若 $F(h+k_1)=1$，$k_0\ne k_1$，则
$$
       \boxed{\qquad
         [q_o(k_1)-q_o(k_0)]
          \,\frac{J(h+k_0)-J(k_0)}{h_o(k_0)}=1+o(1).
             \qquad}                                               \tag{2}
$$
因为 $S_{k_1}(1)=0$，而 $V_{k_1}(1)\ge c$ 由磁荷分式 (3)。这是任意大到任意小的外尾删量用的同一个等式。

## 复邻域上盖

内表乘 $t$。由磁荷分式 (4) 的普通行列式，$S_l$ 和 $V_l$ 在 $|t|<1+c_d$ 一致有界。具体地，$D,E,Q,R_l,C_0$ 依该稿定义，$D$ 为内块，$\|D\|\le1-d$，$R_l=(1-E)^{-1}$。$Q R_l Q^*$ 的迹有统一上盖。$S_l$ 的行列式在该盘内由迹范数上盖控制，$V_l+S_l$ 的行列式只多 $-ww^*/N_l$ 项，其迹范数也有共同上盖。

同样，对 $z\notin Q_R$，取 $V_{l,z}=-D_z^l S_l/\Gamma_{oz}(l)$。它在同一复盘内有一致上盖。用 01 双窗带标，把远标换成 $z$ 附近小体标，向量 $w_z$ 的估计在 $t=1/2$ 用 04 [反向 (2)](../../20261211-scale-information/contact/reverse.md)（1821504f）即给出，因 $S_l(1/2)\ge c$ 且 $-D_z^l S_l(1/2)\le C\Gamma_{oz}(l)$。体标送到点时用逐实点收敛和正规族即可。因此对 $\Delta>0$，
$$
       \frac{S_{k_0}(t)-S_{k_1}(t)}{\Delta}
           =\frac1\Delta\int_0^1\int V_{l(s),z}(t)
                  \Gamma_{oz}(l(s))\,d(k_1-k_0)(z)\,ds,
       \quad l(s)=k_0+s(k_1-k_0)                                  \tag{3}
$$
也一致有界。右侧权质量在归一后恰为一。只须证明 (1) 在 $0\le t\le1/2$。取 $\Delta=0$ 时由真空二点下盖两外表相同。

## 小改变量时的连续性

在这个实段所有 $S_l(t)\ge c$，因为 $S_l(1/2)\ge c$。由同一外表 (3) 用 $t h$ 为内份，
$$
                   V_{l,z}(t)=(1+o(1))V_l(t).
                                                                    \tag{4}
$$
若 $\Delta\to0$，则 $V_l(t)=V_{k_0}(t)+o(1)$。确实对
$X(l)=[J(t h+l)-J(l)]/N_l$ 用中距试验 (4) 及其后固定点的证明，只把该稿的 $h_-$ 换为 $t h$。该步只需 $S_l(t)\ge c$、$X(l)\le C$ 和内表余量，分别由前段及分式 (3) 给出。外改变量至多 $\Delta$。再用 (3) 控 $S_l(t)-S_{k_0}(t)$ 即可。这一连续性对任一子段同样成立。由 (3)–(4) 得 $\Delta\to0$ 时 (1) 的两式。

## 有限改变量

只须对 $\Delta$ 有固定正下盖的子列考虑。下面写
$$
        a=k_0+t h,\quad f=k_1+t h,\quad
        I(t)=J(a)-J(k_0),\qquad N=N_{k_0}.
$$
在 $Q_{1/4}(o)$ 选 $x$ 使 $h_x(h)+q_x(h)\le C_d$。前者用固定余量下体标平均，后者用 $q_x(h)\le C_d G(x,h)$ 和二点可积性，见 04 [分段 (1) 的证明](../../20261211-scale-information/contact/product.md)（1821504f）。记
$$
       \delta(t)=q_x(f)-q_x(a),\qquad D(t)=h_x(a)/\delta(t).
$$
对外增量用同一内表 (1) 及四标，在沿 $l(s)+t h$ 增加的每一点，$\Gamma_{xz}/\Gamma_{oz}$ 可换成 $h_x(a)/h_o(a)$，有一致相对 $o(1)$。特别
$$
     D(0)=(1+o(1))N/\Delta,\qquad
          c\le\delta(0)\le\delta(t)\le C .
$$
$h_x(k_0)\asymp N$ 由 04 共同外标及孔内为空。单调性用正系数。最后的上盖由 $q_x(f)=q_x(t h)-D_x^{t h}S_{k_1}(t)/S_{k_1}(t)$ 和面上导数。亦有
$$
     N\lesssim h_x(k_0)\le h_x(a)\le C N,\qquad
       I(1/2)\le C N,\qquad
          \int_0^{1/2}\Gamma_{xh}(a)\,dt\le C .
$$
第一行的上盖用分式稿在 $S\ge c$ 处的面上混合导数估计，最后用 $q_x(a)\le q_x(f)$。故 $D(t)\asymp N$。

阈值稿 (2) 对内表的每个 $i$ 用 $x$ 作参考点，沿 $h$ 积分并用 $(1+u)^2\le2(1+u^2)$，得
$$
      |D'(t)+I'(t)|
               \le o(1)\,[I'(t)+C N\Gamma_{xh}(a)] .
$$
这里不需 $x$ 与 $h$ 的支撑有间隙，可略去重合点。因而
$$
        D(t)=N/\Delta-I(t)+o(N),\qquad
                             N/\Delta-I(t)\gtrsim N .              \tag{5}
$$
再将同一内表 (1) 沿外增量用于 $i,x$ 两内标，对 $h$ 积分，
$$
  -\frac{d}{dt}\log\frac{S_{k_1}(t)}{S_{k_0}(t)}
       =q_h(f)-q_h(a)
       =(1+o(1))\,\frac{I'(t)}{D(t)} .
$$
用 (5) 从零积分，得到 $S_{k_1}/S_{k_0}=1-\Delta I/N+o(1)$，即 (1) 首行。

最后沿 $l(s)$ 取末段，使孔心磁化的改变量为 $\epsilon$，其中 $\epsilon>0$ 固定且小于 $\Delta/2$。对全段和去掉末段的前缀分别用刚证的首行，两式相减除以 $\epsilon$，得到末段的平均 $V$ 为 $V_{k_0}+o_\epsilon(1)$，用 (3)–(4)。末段的 $V$ 与终表的 $V$ 之差按前节连续性随 $\epsilon\downarrow0$ 一致消失。由此得 (1) 次行。以上所有小量先在半段取得，最后用复邻域上盖传至原剂量及固定阶导数。
