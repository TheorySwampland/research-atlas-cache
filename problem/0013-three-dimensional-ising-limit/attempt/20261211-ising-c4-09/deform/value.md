# 弥散实磁荷的三次变分公式

采用[共同树 (1)](tree.md)、[磁荷凹性 (1)–(2)](../coefficient/charge.md)、[三点容量 (1)][capacity]、[逐点势 (2)](right.md)及其候选输入。$Z$ 是任意真实磁切线的正倍数。$m$ 表质量，$Q=Q_Z$ 为远端实磁荷，$A=-[t^3]Q(t\,\cdot)$，$b(v;x)=DQ(v)$ 的密度满足 $0\le b\le1$。下文用非负有界紧支体窗，不要求变化的窗有共同密度或支撑上盖。

## 结论

定义
$$
 \begin{aligned}
        \mathcal V(v)&=\max_{0\le p\le v}
           \left\{\frac32 m(p)-\frac12\int\frac{p^3}{v^2}-A(p)\right\},\\
        b_*(h)&=\sup_{x,r}\sqrt{K_Z(r)}\,h(B_r(x)).
 \end{aligned}
$$
分母为零处规定被积式为零。令 $p_v$ 为唯一极大点。则在 $v\,dx$ 几乎处处有
$$
 \boxed{\qquad
        \frac{p_v}{v}
           =\sqrt{\left(1-\tfrac23 DA(p_v)\right)_+},\qquad
                            \mathcal V(v)=m(p_v).
 \qquad}                                                           \tag{1}
$$
若 $b_*(h)\to0$，则
$$
 \boxed{\quad
   \sup_{0\le v\le h}
     \left\{|Q(v)-\mathcal V(v)|
       +\int v\,\left|b(v;x)-(p_v(x)/v(x))^3\right|\right\}
                                      =o(m(h)).
 \quad}                                                             \tag{2}
$$
特别地，
$$
 \boxed{\quad
          \sup_{0\le v\le h}\left|Q(v)-\int v\, b(v;x)^{1/3}\right|
                                     =o(m(h)).
 \quad}                                                             \tag{3}
$$
同样可以将 $v$ 的上盖换为任意固定倍的 $h$。**无须** $F(h)$ 有界、$A(h)/m(h)$ 有界或 $h$ 的支撑趋于零。精度是相对于总质量。若需要相对磁荷精度，在 $F(h)$ 有界时有 $Q(h)\ge m(h)/(1+F(h)^2)$。

## 变分问题本身

$A$ 在非负锥上凸，因为 $Q$ 凹，且 $A(p)=\lim_{t\downarrow0}t^{-3}(t m(p)-Q(tp))$。凹性由所引磁荷稿或其实部不等式直接在有界紧支窗上传递。$A$ 有非负三标核，故非负且按窗非减。对固定 $v$ 写 $p=v z,\ 0\le z\le1$。在 $L^\infty(v\,dx)$ 的弱星紧集上，$A(vz)$ 连续，因为核在 $(v\,dx)^{\otimes3}$ 可积，可用有限个矩形的阶梯函数逼近。$\int z^3v$ 下半连续且严格凸于这个区间内任意两枚不同的等价类。故极大点存在唯一。

把允许区间扩大至 $0\le p\le 2v$ 不改极值。确实在 $p>v$ 处降至 $v$，线性项与局部三次项之和增加，$A$ 不增。于是单侧变分给 (1) 首式，$DA$ 按三标核的密度理解。以 $p_v$ 积分，得
$$
                m(p_v)=\int p_v^3/v^2+2 A(p_v).
$$
代回即得 (1) 次式。对 $v\ne0$ 还可写为
$$
       \mathcal V(v)^{-2}=
        \inf_{\nu\ge0,\ m(\nu)=1}
                   \left\{\int \nu^3/v^2+2 A(\nu)\right\}.          \tag{4}
$$
只用有界的 $\nu/v$ 即可。对每个方向先将 $p$ 取为该方向的常数倍，优化常数，再用超过 $v$ 处可以降回的结论。极小点为 $p_v/m(p_v)$。

## 在有限树上精确求解

对[共同树](tree.md)的 $A_{\mathcal T}$ 定义上式的 $\mathcal V_{\mathcal T}$，则
$$
                       \mathcal V_{\mathcal T}(v)=Q_{\mathcal T}(v).
                                                                    \tag{5}
$$
在每枚叶内，给定 $\nu$ 质量 $a_D$，$\int_D\nu^3/v^2$ 的最小值为 $a_D^3/v(D)^2$，由 Hölder 且取正比例达到。若各儿子单位质量的最小代价为 $q_D^{-2}$，则在父盒分配一单位质量的最小代价为
$$
       2\lambda_C+\min_{a_D\ge0,\ \sum a_D=1}
                      \sum_D a_D^3/q_D^2
         =2\lambda_C+\frac1{(\sum_D q_D)^2}.
$$
等号取 $a_D=q_D/\sum_Eq_E$，空盒分零。故最小代价的负二分之一次方恰为树稿的递推。每步都只用正质量盒，在全零窗 (5) 直接成立。

当 $A(h)\le M m(h)$ 且 $b_*(h)\to0$，由[共同树 (1)](tree.md)，三个误差
$$
  |Q(v)-Q_{\mathcal T}(v)|,\qquad
  |A(p)-A_{\mathcal T}(p)|,\qquad
  |\mathcal V(v)-\mathcal V_{\mathcal T}(v)|
$$
在 $0\le p\le v\le h$ 上都是 $o(m(h))$，最后一项只需在同一极值问题中替换三次项。用 (5) 即得 (2) 的第一项。

## 去掉能量上盖

令 $I=m(h)$，按[一次矩稿 (2)](right.md)取
$$
          P_h(x)=\sum_{j\in\mathbb Z}K_Z(2^j)h(B_{2^j}(x))^2,
        \quad D=\{P_h>M\},\quad h_0=h\mathbf1_{D^c}.
$$
于是 $A(h_0)\le C M I$，实际还有 $A(h_0)\le C M m(h_0)$。对每个 $0\le w\le h\mathbf1_D$ 若 $A(w)\le C_0m(w)$，则
$$
                          m(w)\le C_{C_0} I/\sqrt M .              \tag{6}
$$
只证 $m(w)>0$。以 $w\,dx$ 为底测度，中心极大比 $\sup_r h(B_r(x))/w(B_r(x))$ 超过 $a$ 的集合，其 $w$ 质量至多 $C I/a$。直接对见证盒作 Besicovitch 有界重数覆盖即可，先限制半径，再放开，不需要倍增。取 $a=2CI/m(w)$，至少一半 $w$ 质量处有 $P_w\ge P_h/a^2>M/a^2$。按三标能量 $A(w)\asymp\int w P_w$ 得 (6)。

对 $0\le v\le h$，记 $v_0=v\mathbf1_{D^c}$。按[三点容量 (1)][capacity]、三标核比较及 (6)，
$$
       0\le Q(v)-Q(v_0)\le Q(h\mathbf1_D)\le C I/\sqrt M .
$$
有界紧支可测密度的容量上盖由原稿的格近似证明逐字适用，近对角上盖只用密度上界。对变分值，$A(p_v)\le m(p_v)/2$，更有 $DA(p_v)\le3/2$ 在 $p_v$ 的几乎处处，按 (1)。故 $w=p_v\mathbf1_D$ 满足 $3 A(w)\le\int w DA(p_v)\le3m(w)/2$。删去这部分的代价至多 $3m(w)/2$，因其余两项对该次删除均非减。因此
$$
            0\le \mathcal V(v)-\mathcal V(v_0)\le C I/\sqrt M.
$$
先固定 $M$，对 $h_0$ 使用已证结果，最后送 $M\to\infty$。若 $h_0=0$，直接用上述两行即可。至此在没有能量上盖时也得第一项。

## 梯度

对 $0\le v\le h$，$|a|\le1$ 取可测，$0<\eta\le1/2$，置 $w=v(1+\eta a)$。由第一项用于 $2h$ 及 $Q$ 凹性，
$$
 \begin{aligned}
    \eta\int v a\,b(v;x)
       &\ge Q(w)-Q(v)\\
       &\ge \mathcal V(w)-\mathcal V(v)-o(I)\\
       &\ge \eta\int v a (p_v/v)^3-C\eta^2 I-o(I).
 \end{aligned}
$$
末行在 $w$ 的极值问题试用 $p_v\le 2w$，只将分母 $(1+\eta a)^2$ 的倒数展开。取 $a$ 为 $(p_v/v)^3-b(v;x)$ 的符号，除以 $\eta$，先送 $b_*\to0$ 再送 $\eta\to0$，得 (2)。由 $|x^{1/3}-y^{1/3}|\le |x-y|^{1/3}$、Hölder 及 (1) 即得 (3)。

此处只是以 $v$ 自身加权的梯度近似。极小质量的异常标记可有[两剂量稿](pulse.md)所示的响应比，不能将 (2) 提升成对所有外点剂量曲线的相对一致估计。

[capacity]: ../../20261211-scale-rigidity/capacity/continuum.md
