# 平面局域代数的乘积表示与量子互信息

**命题。** 取最近邻临界自由态的任一实际磁切线。使用[单面分隔][sharp]、[片迹比较][subplane]、[开壳分隔][open]及其原格输入。令 $D_s\subset H$ 为零时平面内的开圆盘，半径 $s$，$D_s^{\mathrm{out}}=H\setminus\overline{D_s}$。按[单面重建][single]用区域内的片迹乘法与局部重采样投影生成 von Neumann 代数 $\mathcal M(O)$。在 $0<R<S$ 时，乘法给出正规同构

$$
 \mathcal M(D_R)\ \bar\otimes\ \mathcal M(D_S^{\mathrm{out}})
       \longrightarrow \mathcal M(D_R)\vee\mathcal M(D_S^{\mathrm{out}}).
 \tag{1}
$$

写真空态为 $\omega$，互信息 $I(R,S)$ 为它相对于其两个边际的正规乘积态的 Araki 相对熵。对 $R<S\le 2R$ 有一致双边界

$$
            c\,\frac{R}{S-R}\le I(R,S)\le C\,\frac{R}{S-R}.
 \tag{2}
$$

这包括全部重采样算子。下界只需片迹。命题不要求伸缩协变或先取出 CFT。以下证明也给一个非平凡的局部矩阵元公式 (9)。外部是整片无界补域，未假设它与圆盘是 Haag 对偶。$S\ge 2R$ 的衰减另见[远距稿](decay.md)。

## 扩大两个代数

平面迹律是 $\pi$，Hilbert 空间 $L^2(\pi)$，真空向量 $1$。取 $d=(S-R)/8$。按半径分区，记各区的全部线性磁迹为

| 记录 | 平面半径 |
| --- | --- |
| $u$ | $<R$ |
| $e$ | $R$ 到 $R+3d$ |
| $r$ | $R+3d$ 到 $R+5d$ |
| $f$ | $R+5d$ 到 $S$ |
| $v$ | $>S$ |

边界圆周在迹的二阶范数中可略。用标准 Borel 坐标作条件化。置 $m=(e,r,f)$，$\nu_e=\pi(du\mid e)$，$\rho_f=\pi(dv\mid f)$，定义

$$
             p_m(u,v)=\frac{d\pi(du,dv\mid m)}{d(\nu_e\otimes\rho_f)} .
$$

此密度有正的双向界，见下节。乘以 $\sqrt{p_m}$ 后得到空间

$$
 \int^\oplus [H_e\otimes K_f]\,\pi(dm),\qquad
      H_e=L^2(\nu_e),\qquad K_f=L^2(\rho_f).
 \tag{3}
$$

考虑两个扩大代数

$$
 \mathcal A=\int^\oplus B(H_e)\,\pi(de),\qquad
 \mathcal B=\int^\oplus B(K_f)\,\pi(df).
$$

它们在 (3) 上分别逐纤维作用于一个因子。由于 $\pi(de,df)$ 与 $\pi(de)\pi(df)$ 等价，乘法是 $\mathcal A\bar\otimes\mathcal B$ 的忠实正规表示。事实上只需按 $(e,f)$ 再分解，附加的是非零重数空间 $L^2(\pi(dr\mid e,f))$。这是 (1) 对扩大代数的版本。

圆盘内的生成元都在 $\mathcal A$。乘法显然。设 $w$ 是更新块 $U_0\Subset V_0\Subset D_R$ 的记录，$u=(w,u')$。投影所用的参考律 $\lambda$ 只看 $V_0\setminus U_0$ 的记录。记 $s=d\nu_e(dw\mid u')/d\lambda$。按[局部投影公式 (1)][projection]，原投影用的条件密度是

$$
       s(w)\,p_m(w,u',v)\Big/\int p_m(a,u',v)\nu_e(da\mid u').
$$

乘 $\sqrt{p_m}$ 换空间后，投影只剩

$$
         h(w,u')\longmapsto s(w)^{-1/2}
                          \int s(a)^{1/2}h(a,u')\,\lambda(da).
$$

特别地，它与 $r,f,v$ 无关。外侧同理。限制扩大代数的正规表示即得 (1)，也可在这两个扩大代数上证明互信息上界。此处用的 $U_0,V_0$ 可取任意正距嵌套的有界开片，只要求边界面积为零。

## 分开的两层壳

先取 $R<S\le 2R$。写 $x\in H$，$z$ 为法向坐标。用两个齐次 Lipschitz 函数

$$
         a(x,z)=|x|+|z|,\qquad b(x,z)=\max(|z|,|x|-|z|).
$$

取开壳 $R+d<a<R+2d$ 和 $R+6d<b<R+7d$。上半壳中的体记录分别为 $y,t$，下半壳反射回上半壳后记作 $y',t'$。四个记录都只读半壳的开内点。开壳中切去零时面不失体资料，因为截去薄带的体测试在二阶范数中收敛。两个全壳都使内外给定壳后独立。

最后一句用[球壳稿第二节][sphere]的原格证明，与该稿后文的尺度前件无关。这里 $a,b$ 的正等值面均为有限个锥面及圆盘的并，沿每条原点射线各交于一点。把球的半径函数改为 $a,b$ 即可。为明确几何条件，在固定宽度开壳的中三分之一取间隔为 $Lh$ 的水平集，$h$ 小于壳宽的固定小倍数，$L$ 足够大。因为两函数的 Lipschitz 常数不超过二，各层相距至少 $Lh/2$。每层可用 $O((R/h)^2)$ 个有界重数的半径 $h$ 小盒覆盖，稍大盒仍在开壳，格点步长远小于 $h$ 时穿越路径必击中每一层的覆盖。待分隔的端面可各自分成有限片作赔率比较。于是球壳稿所需的覆盖、间隔、端点比较和报告传递均成立。这里只需固定 $d/R>0$ 时的条件独立，开壳证明内部的常数无需对 $d/R$ 一致。

给定 $m$，令 $\mu_e=\mathcal L(y\mid e)$，$\lambda_f=\mathcal L(t\mid f)$，并写

$$
 k_m(u,v;y,t)=
 \frac{d\mathcal L(y,t\mid m,u,v)}{d(\mu_e\otimes\lambda_f)} .
$$

置 $L=C(1+R/d)$。下列每一项的对数绝对值均以 $L$ 为界，$C$ 可统一放大。

$$
 \frac{d\pi(de,df)}{d(\pi(de)\pi(df))},\qquad p_m(u,v),\qquad
                       k_m(u,v;y,t).
 \tag{4}
$$

说明分片计数。若要比较两组，一组可分成 $n$ 片，每片到另一整组的间距至少是片径的固定正倍数，则额外给定任意平面片迹之后，两组条件联合律对条件边际乘积的对数密度绝对值至多 $C n$，假定待比较部分与已知部分不交。先在原格对已知部分使用有限强度逐站高斯报告，逐片按条件密度的链式法则。每一步已读的片只给共同删站和实场，故可用[任意实场的赔率比较][odds]。再按[片迹稿第一节][subplane]将整条不等式一次传到连续场，最后增大报告强度。即便分片在体中，传递时也只需条件平面上的报告，因为逐片步骤全部在原格完成。圆片、圆环与无界片由内部有限矩形穷尽。体读数先取离开零时面的紧支测试，片迹读数按所在片的内核穷尽。条件密度结论由非负乘积检验和单调类得到。

* 第一项分割 $e$，取直径 $O(d)$ 的片即可。对 $p_m$ 先比较 $u$ 和 $(r,f)$，条件 $e$。再比较 $v$ 和 $(u,e,r)$，条件 $f$。分割有界的内侧区域，离有效边界的深度在 $h$ 到 $2h$ 时取直径 $\asymp h$ 的块，最薄一层取 $h=d$。每个二幂层至多 $C(1+R/h)$ 块，总数 $O(1+R/d)$。
* 对 $k_m$ 先比较 $y$ 和 $(u,r,f,v)$，条件 $e$。再比较 $t$ 和 $(u,e,r,v,y)$，条件 $f$。在任一半壳，高度 $z$ 处到要比较的另一组的距离至少 $c(d+z)$。对于两壳之间的距离，可用 $a$ 的 Lipschitz 性，在外壳侧壁有 $a\ge R+6d+2z$，在顶盖有 $z\ge R+6d$。内壳高度与外壳不同也不影响这一估计。对 $z$ 在 $h$ 和 $2h$ 之间的二幂带用直径 $\asymp h$ 的块，底带取 $0<z<2d$，顶盖取 $O(1)$ 块。每层需 $O(1+R/h)$ 块。两个同斜率的平行侧壁会使这一步的费用变大。

这样得到 (4)。$S>2R$ 时，可直接取 $2R$ 的外部代数再限制。


## 从两个独立半壳拆出平方根

写

$$
      h_m(u,v;y,t)=\sqrt{p_m(u,v)}\,k_m(u,v;y,t).
$$

给定 $m,u,v$，上下两组半壳独立同律。故再给两组半壳，$(u,v)$ 的条件密度对 $\nu_e\otimes\rho_f$ 为

$$
 \frac{h_m(u,v;y,t)\,h_m(u,v;y',t')}
 {\int h_m(w,q;y,t)\,h_m(w,q;y',t')\,\nu_e(dw)\rho_f(dq)}.
 \tag{5}
$$

按两个全壳的分隔，(5) 等于

$$
                       P_e(u;y,y')\,Q_f(v;t,t').
 \tag{6}
$$

这里 $P_e,Q_f$ 各自归一。具体说，给定内壳后，$u$ 和 $e$ 的内侧部分在内，其余外侧资料包括 $r,f,v,t,t'$ 在外。壳中的 $e$ 已由壳读出，其余 $e$ 可分别放回内外，故 $u$ 的条件律只需 $e,y,y'$。外壳对 $v$ 给同样结论。该论证对无界外部按开域穷尽成立。由 (4)，所有密度在相应条件边际的积测度上等价，故可分别取对数，所有对数绝对值均为 $O(L)$。

记 $J$ 为在 $(u,v)$ 上减去 $\nu_e\otimes\rho_f$ 均值，$J_u,J_v$ 分别减去 $\nu_e,\rho_f$ 均值。对 (5)、(6) 取对数再用 $J$，有

$$
 J\log h_m(\cdot;y,t)+J\log h_m(\cdot;y',t')
                = J_u\log P_e(\cdot;y,y')+J_v\log Q_f(\cdot;t,t').
$$

以独立的 $\mu_e(dy')\lambda_f(dt')$ 积分，再减去全式对 $(y,t,y',t')$ 独立积分的一半。得到

$$
       h_m(u,v;y,t)=c_m(y,t)\,A_e(u;y)\,B_f(v;t),
 \tag{7}
$$

其中三个因子都在 $[\exp(-CL),\exp(CL)]$ 内。$A_e$ 只用 $e,y,u$，$B_f$ 只用 $f,t,v$，$c_m$ 与 $u,v$ 无关。可以取 $\log c_m$ 为 $(u,v)$ 平均的 $\log h_m$。其余两因子由上式右边各项单独取平均再指数化得到。这个推导不在零测对角上令两份半壳相等。

由于 $k_m$ 是条件概率密度，(3) 中真空向量为

$$
       \sqrt{p_m}=\int c_m(y,t)\,A_e(\cdot;y)\otimes B_f(\cdot;t)\,
                                      \mu_e(dy)\lambda_f(dt).
 \tag{8}
$$

特别地，设 $a\in\mathcal A$、$b\in\mathcal B$。把 (8) 对真空的两份分别展开，再按 (5) 的分母还原两半壳的真实联合律，就有

$$
 \boxed{\quad \omega(ab)=E[\Phi(a)\Psi(b)],\quad
    \Phi(a)=\frac{\langle A_e(\cdot;y'),a_e A_e(\cdot;y)\rangle}
                       {\langle A_e(\cdot;y'), A_e(\cdot;y)\rangle},\quad
    \Psi(b)=\frac{\langle B_f(\cdot;t'),b_f B_f(\cdot;t)\rangle}
                       {\langle B_f(\cdot;t'), B_f(\cdot;t)\rangle} .\quad}
 \tag{9}
$$

期望按切线本身取。两个插入 $\Phi,\Psi$ 分别只读 $(e,y,y')$ 和 $(f,t,t')$，逐个保单位，界为 $e^{CL}$ 乘算子范数。它们通常不是正泛函。逐点纤维矩阵元仅在各自几乎处处意义下使用，积分给正规泛函。

## 真空受乘积态支配

定义正迹类算子

$$
 C_e=\int |A_e(\cdot;y)\rangle\langle A_e(\cdot;y)|\,\mu_e(dy),
 \qquad
 D_f=\int |B_f(\cdot;t)\rangle\langle B_f(\cdot;t)|\,\lambda_f(dt).
$$

两者迹都在 $[e^{-CL},e^{CL}]$ 内。由 (8) 对任意向量测试再用 Cauchy，

$$
       |\sqrt{p_m}\rangle\langle\sqrt{p_m}|
                              \le e^{CL}\, C_e\otimes D_f .
$$

以 $\pi(de),\pi(df)$ 为底测度、逐纤维用 $C_e/\operatorname{tr}C_e$ 及 $D_f/\operatorname{tr}D_f$ 为密度，定义正规态 $\sigma_A,\sigma_B$。按 $m$ 积分并用 (4) 的第一项，得到整个扩大代数上的态序

$$
                 \omega\le e^{CL}\sigma_A\otimes\sigma_B .
 \tag{10}
$$

因此扩大代数的互信息至多 $CL$。给出一个避免无穷熵相减的证明。两边分别用有限维含单位子代数递增逼近。具体可逐纤维用可测正交基截取前 $n$ 个方向，余空间只留标量，按底空间的递增有限分割作阶梯函数，并让分割区分维数 $0,1,\ldots,n$ 和大于 $n$。这些子代数的并强稠密。限制到有限维上，(10) 与对数的算子单调性给相对熵上界 $CL$，奇异支持可加正则项后送零。该相对熵恰为互信息加两个边际相对熵。用[一般 von Neumann 代数的相对熵积分表示，式 (1.5)、定理 3.19][entropy]传回极限。具体对正规态 $\eta,\xi$ 写

$$
 E_t(\eta,\xi)=\sup_{0\le z\le1}(\eta(z)-t\xi(z)),\qquad
 D(\eta\Vert\xi)=\int_1^\infty
       \left[\frac{E_t(\eta,\xi)}t+\frac{E_t(\xi,\eta)}{t^2}\right]dt .
 \tag{11}
$$

正压缩的强稠密性与单调收敛给逼近结论。限制到子代数使两个上确界不增，从而得 (2) 的上界。

## 片迹给下界

取 $\ell=S-R\le R$。在半径 $R$ 的圆周上选 $N\ge c_K R/\ell$ 个点，两两弦距至少 $K\ell$。当 $K\ell$ 大于直径时取一个。沿每个点的径向，在半径 $R-\ell/4$ 和 $S+\ell/4$ 放半径 $\ell/10$ 的两枚非负光滑概率窗。各读数除以自身标准差，得到成对变量 $U_i,V_i$。两点正下界、固定倍距离可比及面核的可积上盖，给 $E U_iV_i\ge c>0$，四阶矩由 Wick 上盖控制。把两变量按对称阈值 $M$ 截断并除以 $M$，选大而固定的 $M$，则仍有乘积期望至少 $c_0>0$，各自均值零。

按 $i$ 依次给出整对窗所在片的全部记录。比较其联合律与两侧独立、各侧保留原边际的积律。由[片迹比较][subplane]，当前一对在此前全部记录下的条件律对无条件律的对数密度绝对值至多 $C K^{-\alpha}$，$\alpha>1/2$。在独立两侧的积律下分别作单侧比较，亦有此界。正常数可统一放大覆盖盘内的欧氏位置变化。取 $K$ 足够大，每一步两份条件律下的截断乘积期望至少相差 $c_0/2$。故每步条件相对熵由 Pinsker 给出一致正下界。链式法则相加得 $cN$。若此前两份历史已经奇异，则总相对熵无穷，上界已排除这种情形。把量子态限制到这些片迹乘法的交换代数，即给 (2) 下界。

[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[subplane]: ../../20261211-tangent-uniqueness/fk/subplane.md
[open]: ../../20261211-tangent-uniqueness/box/markov.md
[single]: ../../20261211-tangent-uniqueness/fk/single.md
[projection]: ../../20261211-tangent-uniqueness/fk/projection.md
[sphere]: ../../20261211-conformal-locality/radial/space.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[entropy]: https://arxiv.org/pdf/2607.05195#page=37
