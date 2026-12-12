# 一个公共自旋和两个递增的实函数

只用最近邻的零场临界自由原图。下列比较的**整个加边图仍是零场铁磁图**。读数则是两份磁窗的差，不能直接对读数套 FKG。本页的正负号判据只需一枚外部自旋、四条可调的正键和两个固定的递增函数。原格上就有精确的负平方恒等式。将它和 t13s 的[远端磁荷恢复][charge]相接，得到全律判据。不同于[反向倾斜][opposite]的强场读数，这里不向读数所在区域施加任何场。

## 四枝和标定

独立的场密度 $X_R=u_R\sigma_{\lfloor R\,\cdot\rfloor}$ 与 $X_S=u_S\tau_{\lfloor S\,\cdot\rfloor}$ 都按同一正高斯探针的真实标准差归一，$u_R\asymp1/g_R$。取一枚非零、非负、光滑紧支的 $f$，记
$$
 A_R=X_R(f),\quad p_R=\lfloor R^2\rfloor e_1,\quad
     h_R=E[A_R\sigma_{p_R}]>0,\quad C_R=E\cos A_R,\quad
     B_R=\frac{E[\sigma_{p_R}\sin A_R]}{h_R}.                        \tag{1}
$$
这些量都在各自**单独**的未加边格上取。$S$ 层同理。取
$$
         d=\tfrac12\min(h_R,h_S),\qquad
         \alpha_R=d/h_R,\quad\alpha_S=d/h_S .
$$
取两组这样的格，每组两张，组号为 $j=1,2$。取一枚公共自旋 $H$，从它到两张 $R$ 格的 $p_R$ 各加一条强度 $\operatorname{arctanh}\alpha_R$ 的边，到两张 $S$ 格的 $p_S$ 各加强度 $\operatorname{arctanh}\alpha_S$ 的一条边。没有其它加边。条件于 $H$ 后四张格独立，一张 $R$ 格的密度恰为 $1+H\alpha_R\sigma_{p_R}$。$H$ 仍公平，这也直接定义无限格上的律。单张原格边际完全不动。

只看两组的差值 $Z_j=A_R^{(j)}-A_S^{(j)}$。对实数 $z$ 取
$$
           F(z)=z+\sin z,\qquad G(z)=z-\sin z .
$$
二者非减且二阶矩有限。记协方差按加边后的联合律计算。由翻号对称性，
$$
  E[Z_j\mid H]=0,\qquad
  E[\sin Z_j\mid H]=H d(B_R C_S-C_R B_S).
$$
特别地，$E[\sin Z_j\,\sigma_{p_R}\tau_{p_S}]$ 在原乘积下为零。由给定 $H$ 后两组独立有
$$
   \boxed{\quad
     d^{-2}\operatorname{Cov}\big(F(Z_1),G(Z_2)\big)
                              =-(B_R C_S-C_R B_S)^2 .
     \quad}                                                         \tag{2}
$$
因此符号的有效问题在于下盖。可以把全部 $S$ 层翻号，此时读数变成和，连接 $S$ 的边改为负。原表述中没有负键，但函数不随第二份自旋增加。

## 全律判据

采用[索引](INDEX.md)的前件。以下两项等价。

1. 题面方差归一的全律唯一性 C。
2. 对每枚固定非负非零紧支平滑 $f$ 有
   $$
             \liminf_{\min(R,S)\to\infty}
               d^{-2}\operatorname{Cov}\big(F(Z_1),G(Z_2)\big)
                                      \ge0.                        \tag{3}
   $$
   可将 $R,S$ 限在正整数。可以只在每枚 $f$ 的充分小正倍数上要求 (3)，幅度吸收在 $f$ 中，$F,G$ 始终不变。

证明如下。用[远端响应 (2)–(3)][charge]于 $\sin A_R$ 和 $A_R$，每次内盒半宽为 $O_f(R)$，外站 $p_R$ 的格距为 $\asymp R^2$。$A_R$ 远端系数恰为 $u_R\int f$。因此
$$
  h_R=u_R G(p_R)(\textstyle\int f+O_f(R^{-\gamma})),\qquad
  B_R=\frac{\ell(\sin A_R)}{u_R\int f}+O_f(R^{-\gamma}).
                                                                    \tag{4}
$$
沿任何取得切线 $X$ 的列，$C_R\to E\cos X(f)$，$B_R\to\mathcal L_X(\sin X(f))/\int f$，其中 $\mathcal L_X$ 是以 $\mathcal L_X X(f)=\int f$ 归一的远端泛函。由此 C 蕴涵 (3)。

反向取任意两条切线 $X,Y$。在 (2) 中对 $t f$ 取两格极限，$t>0$ 足够小时余弦期望都非零，得到
$$
       \frac{\mathcal L_X(\sin t X(f))}{E\cos t X(f)}
           =\frac{\mathcal L_Y(\sin t Y(f))}{E\cos t Y(f)} .         \tag{5}
$$
指数矩和有界支撑上的 $\mathcal L$ 一次范数上盖给零附近解析性。将 $t$ 换为 $-{\rm i} t$，奇偶性给出两份 $L_X(t f)=L_Y(t f)$。对任意固定 $f$，两侧在整条实轴上实解析，故可去掉小参数限制。调用[两次同点微分][charge]即恢复整个场律。网格取整只用固定探针方差单位下对小幅伸缩的一致连续性，见[原格比较][mesh]。

这个判据未要求独立地知道两点核。若 C 失败，则存在一枚固定 $f$ 和两列整数格宽分母，使 (2) 的归一协方差在这两列保持严格负的常数余量。由解析性，可在同一方向取任意小的充分小倍数，余量可依赖倍数。只用未归一的协方差趋零没有作用，因为此时 $d$ 本身已趋于零。

## 读数偏离时的顺序

对任意奇的非减函数 $T$，若 $0\le T(v)-T(u)\le v-u$ 对 $u<v$，则 $T$ 与 $\mathrm{id}-T$ 均非减，且
$$
    \operatorname{Cov}(T(Z_1),Z_2-T(Z_2))
                             =-\big(E[T(Z_1)\mid H=1]\big)^2 .
$$
若对所有这种 $T$ 有非负下盖，则两种给定 $H$ 的单实数差值律相同。只假定两种律按任一方向随机有序也足够，因为均值恰好相同。相同格宽时交换层再翻号给出精确同律。不同格宽下的顺序或 (3) 都仍待证。由于 (2) 的两枝法向正好相反，普通反射正性对同一函数的平方下盖也未给出 (3)。

[charge]: ../20261211-tangent-uniqueness/transport/charge.md
[mesh]: ../20261211-tangent-uniqueness/transport/mesh.md
[opposite]: ../20261211-conformal-locality/choice/magnetic/opposite.md
