# 两层磁场的反对称法向流

采用[单面远端磁荷](charge.md)、[单标记高度](height.md)与[反号远端标记](../energy/normal.md)的候选前提。本页把同一差场测试的 $p,d,b$ 放到上半空间一个双层读数的两个端点上。不同于只移动一枚和场标记，这里还在同一面外点插入另一层的场。以下只用固定的面磁柱多项式 $G$，取其奇部。

## 三个端点量

记 $x=(z,h)$，$h>0$，$D=X-Y$ 是面差场，$\mathcal L_+$ 作用在两层体场上。定义
$$
 \begin{aligned}
 c(h)&=2\pi h K(h),\\
 I_h(G)&=-c(h)^{-1}\int_{\mathbb R^2}
          \mathcal L_+\big[G(D)(\partial_3 X)(x)Y(x)\big]\,dz,\\
 J_h^v(G)&=-c(h)^{-1}\int_{\mathbb R^2}
         \mathcal L_+\big[G(D)(\partial_3 X)(x)\,
                             v(z)\cdot\nabla_{\parallel}Y(x)\big]\,dz .
 \end{aligned}                                                     \tag{1}
$$
这里 $K(h)$ 为单层二点，$v$ 为光滑紧支水平向量场，等于 $z$ 于包含所有面窗的一片开集。乘积按独立两层的分离核计算。$\mathcal L_+$ 在 $x$ 附近可先取大而固定的远距离再作点极限，等价地把面外腿按小壳投影。两层交换时 $G$ 改号，故 $I_h$ 中的乘积可以换成 $\tfrac12[(\partial_3 X)Y-X\partial_3Y]$。下文不假设这条流守恒。

[复合稿](compose.md)的三个系数满足
$$
 \boxed{\begin{array}{lll}
      \displaystyle\lim_{h\downarrow0}I_h(G)=d_X(G),&&
      \displaystyle\lim_{h\to\infty}I_h(G)=p_X(G),\\[2mm]
      \displaystyle\lim_{h\downarrow0}J_h^v(G)=b_X(G),&&
      \displaystyle\lim_{h\to\infty}J_h^v(G)=0 .
 \end{array}}                                                      \tag{2}
$$
$h K(h)$ 在小高度趋于无穷，大高度趋零，故不能按未归一化的端点极限使用 (2)。

## 化为一个概率核

将 $G(D)$ 的各个因子分成两层。对含法向导数的第一层，作共同法向平移的导数并移到所有面腿，$\mathcal L_X$ 本身平移不变。也可在固定远窗上操作，将远窗上的导数最后去掉，按[高度稿 (4)](height.md)之后的远腿估计其贡献趋零。按[反号单流删除](../../20261211-conformal-locality/choice/magnetic/delete.md)，设
$$
  k_0(r)=-K'(r)/r,\quad r=|x-(w,0)|,\qquad
  P_h(z-w)=\frac{h k_0(r)}{c(h)} .
$$
在 $x$ 与 $(w,0)$ 使用一枚反号腿及一枚反号法向导数，余下第一层的面读数按删图律 $\Sigma$ 计算。写 $\mathcal L_{+,xw}$ 为同一个删图权下的两份远端磁荷之和。具体地，先对完整与删除后各自的面读数乘上相应远窗除以**原图**二点，再对删除权平均。它仅是一个泛函，不要求逐张删图的远端极限。第二层 $Y$ 保持原律。则
$$
 I_h(G)=\int\!dw\int\!dz\ P_h(z-w)\,
         \mathcal L_{+,xw}\big[Y(x)(\nabla_w G)(\Sigma-Y)\big] .   \tag{3}
$$
$J_h^v$ 同式，把 $Y(x)$ 换成 $v(z)\cdot\nabla_\parallel Y(x)$。在带远端的一项，$\mathcal L_{+,xw}$ 存在性的含义是固定面外点、固定多个面窗和法向腿的积分。可先在 $w$ 的分离紧集取法向导数，再对余下碰撞作 Wick 上盖。第一层若带远腿，上盖仍为删图以外的完整图 Wick，远腿至少配一枚固定面标。分母 $K(l)$ 由这条边支付。第二层若带远腿则用原来的 $\mathcal L_Y$。垂直平移等式在固定高度区间亦可先积分再取导数，故没有在面内假设独立的单腿导数绝对可积。

这里 $P_h$ 在水平面上质量一，且
$$
      \int_{|z-w|>Lh}P_h(z-w)\,dz
                   =\frac{K(h\sqrt{1+L^2})}{K(h)}
                   \le C(1+L)^{-2a},\qquad a>1/2.                 \tag{4}
$$
这是极坐标积分。对每枚固定测试，(3) 的泛函部分由常数一致上盖。第一层的面窗由上面的带或不带远腿 Wick 上盖。第二层在固定 $x$ 处有一枚点标。无远腿时，它必须配到一个面窗。带远腿时它可配到远腿，先令远距趋无穷，该项除以 $K(l)$ 后有界。其余配到面窗时，面窗的二点行和有一致上盖。对水平导数也一样，可用第二层平移不变性把它移到其余固定面窗上，因 $\mathcal L_Y$ 平移不变。故 $J_h^v$ 的对应上盖只多 $\|v\|_\infty$。这些估计说明 (1) 的全空间积分收敛，且 (4) 可用于去尾。

## 大高度

在 (3) 中若远腿落在第一层，第二层 $Y(x)$ 要配一枚固定面标，得到 $O_G(K(h))$。若落在第二层，因点和面窗远离，
$$
        \mathcal L_Y[Y(x)H(Y)]\longrightarrow E H(Y)
$$
对固定面磁柱多项式 $H$ 成立，误差对 $w$ 在固定紧集、$|z-w|\le Lh$ 时一致。证明同[高度稿 (5)](height.md)。先把远端投到半径大于 $C_Lh$ 的外壳，点投到自身的 $h/4$ 小壳，两份有界代表的积有统一上盖，再对面窗用相对混合。第一层余下的删图读数按[单端标记 (1)](../energy/normal.md)趋于 $M_w$。由 (4) 去掉 $L$ 的限制，得到 $\int M_w E_Y \nabla_wG(\Sigma-Y)\,dw=p_X(G)$。$J_h^v$ 另有 $\operatorname{supp} v$ 的固定面积，而 $P_h\le C h^{-2}$，故极限为零。

## 小高度

先固定 $L$，只在 $|z-w|\le L h$ 上计算。两反号腿在直径 $O_L(h)$ 范围内。归一化后，它们对与 $w$ 保持固定正距的面读数给出的删图平均趋于原图平均，带远端泛函也成立。详细地，先把 $T_x$ 在自身固定比例高度的小壳上投影，代价至多 $C\sqrt{K(h)}$。把 $w$ 处法向导数投影到不碰前一壳的小壳，代价至多 $C\sqrt{K(h)}/h$，由[镜奇投影的核对](../energy/normal.md#两端各自的壳投影)。如需两壳避开，可使半径小于 $h/8$。乘积除以 $h k_0(r)\asymp_L K(h)/h$ 有界且均值一，与其余分离面标用相对混合。若含远端泛函，按[远端近似](charge.md)先投到共同固定外壳再作同一比较。对面窗中的分离条件最后去掉小带，删图上盖只用完整面 Wick，远腿与其它面标配对的上盖仍然一致。

故 $I_h$ 极限为
$$
          \int \mathcal L_+[Y(w)\nabla_w G(D)]\,dw
                            =\tfrac12\mathcal L_+[S(\nabla G(D))].
$$
第二层点到面上的极限可用核连续性及面窗二点行和去掉近带。若是 $J_h^v$，先在第二层用平移把水平导数移到其它面窗，取极限，再分布意义移回。因 $v(w)=w$ 于所用开集，结果为
$$
 \mathcal L_+\!\left[\int(w\cdot\nabla_\parallel Y)(w)\,
                                  \nabla_w G(D)\,dw\right]
       =\tfrac12\mathcal L_+\!\left[
               \int (w\cdot\nabla_\parallel S)(w)\nabla_w G(D)\,dw\right]
       = b_X(G).
$$
这就给出 (2)。

## 实指数的核对

形式取 $G(d)=e^{d(f)}$，写 $M=E e^{X(f)}$，$m(x)$ 为平面源 $f$ 下的体磁化，$s(x)=D L_X(f)[\delta_x]$ 为远端磁荷在体点的源导数。按所有固定阶系数展开，或用固定 $h$ 下的绝对指数矩，(1) 中第一行的双层读数给
$$
             I_h(G)/M^2=\frac1{c(h)}
                       \int\big(m\,\partial_3 s-s\,\partial_3 m\big)\,dz .
$$
这是一条 Wronskian 公式，体点在高度 $h$。两层相反的远端磁荷相消。$f\ge0$ 时，$m,s\ge0$，竖直向外 $m$ 不增、$s$ 不减。前者由[反号腿式 (6)](../energy/normal.md)直接计算。后者在同一式上保留远插入，删除后非负场磁化至多为完整图的磁化，由 GKS 或先把鬼点接入再逐键添加即可。因此该积分被积式非负。在一般 $G$ 上没有使用这样的符号，也未获得对 $J_h^v$ 独立于测试分辨率的上盖。
