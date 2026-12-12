# 首根相切时，两张热核必须有同一方向的序

对任意两枚实际磁场切线 $X,Y$，允许各乘正常数。对 $Z=X,Y$ 采用[热极点稿](thermal.md)的 $M_Z,H_Z,F_Z,\Lambda_Z$。设 $v$ 是处处正的 Schwartz 窗，且
$$
 F_X(v)=F_Y(v)=1,\qquad
 F_X(v+t f)\le F_Y(v+t f)
       \quad\text{对每个实紧支光滑 }f\text{ 及充分小的 }|t|.     \tag{1}
$$
允许邻域半径依赖 $f$。这是附加假设。极值取得问题仍见 [t13v 的倍率接触][extremal]。本页给出新的二阶必要条件。尤其使用了 t13s 的[短点平方][square]、[热秩一][rank]和[热响应][heat]。

记
$$
 \begin{aligned}
 d_Z&=-D M_Z(v)[v]>0,\qquad
      n=-D M_Z(v)/d_Z=D F_Z(v),\\
 B_Z(f,g)&=D^2 M_Z(v)[f,g]/d_Z,\qquad
              e_Z=-\Lambda_Z(\cos Z(v))/d_Z>0,\\
 A_Z(f,g)&=\Lambda_Z(Z(f)Z(g)),\qquad
 T_Z(y)=\operatorname{Cov}(Z(\phi)^2,Z(\tau_y\phi)^2),
 \end{aligned}
$$
$\phi$ 为热定标使用的同一枚非负紧支光滑概率窗。$n$ 对两边相同，由 (1)；$n$ 是在每个紧集有正本质下界的局部有界密度，由[严格 Rayleigh][ray]。$e_Z$ 严格正用[热极点 (1)](thermal.md)。

## 混合二阶导数逐项有序

对所有非负紧支光滑 $f,g$，
$$
                    \boxed{\qquad B_X(f,g)\le B_Y(f,g).\qquad}      \tag{2}
$$
证明如下。设 $L=B_X-B_Y$。对 $n(w)=0$，由 $M_Z((v+t w)/F_Z(v+t w))=0$ 二次求导有 $F_Z''(v)[w,w]=-B_Z(w,w)$，故 $L(w,w)\ge0$。这里仅在共同切超平面上有半正定性，没有在全空间假定二阶导数的符号。

令 $\phi_{x,h}$ 是半径 $h$ 的非负光滑单位质量磨光窗，记 $n_{x,h}=n(\phi_{x,h})$。对每个紧盒 $D$，
$$
             \int_D |B_Z(\phi_{x,h},\phi_{x,h})|\,dx\to0.          \tag{3}
$$
确实 $M_Z(v)=0$，故 $D^2 M_Z$ 的表示中可从 $Z(\phi_{x,h})^2$ 扣去零场均值。[短点平方式 (1)][square]对上确界至多一且支在 $D$ 的一切权有一致估计，取权为该导数的符号乘 $D$ 的指示，乘 $\cos Z(v)$ 后用 Cauchy 即得。

取 $w=\phi_{x,h}/n_{x,h}-\phi_{y,h}/n_{y,h}$。展开 $L(w,w)\ge0$，得
$$
 2 L(\phi_{x,h},\phi_{y,h})
   \le \frac{n_{y,h}}{n_{x,h}} L(\phi_{x,h},\phi_{x,h})
       +\frac{n_{x,h}}{n_{y,h}} L(\phi_{y,h},\phi_{y,h}).
$$
在固定紧盒上两个比值一致有界，乘 $f(x)g(y)$ 积分，用 (3) 即得 (2)。整个论证避免在零测对角上直接取核值。

对任意非负紧支光滑 $g$ 还可得
$$
                \frac{D H_X(v)[g]}{H_X(v)}
                     \ge\frac{D H_Y(v)[g]}{H_Y(v)}.                 \tag{4}
$$
确实，用 (2) 于 $f=\tau_y\phi$，同除以 $n(f)>0$。把一条磁腿送至无穷远，[磁端式][mag]给 $B_Z(f,g)/n(f)\to-DH_Z(v)[g]/H_Z(v)$。Schwartz 尾同[热极点稿 (2)](thermal.md)。

## 两种热序同时成立

$T_Z(y)>0$ 对大 $|y|$ 成立。令
$$
                         C_*=\limsup_{|y|\to\infty}
                            \frac{e_X T_X(y)}{e_Y T_Y(y)} .
$$
则 $C_*<\infty$，且对任意非负光滑紧支 $f,g$ 以及任意积分零的实光滑紧支 $w$ 同时有
$$
 \begin{aligned}
 C_* A_X(f,g)&\le A_Y(f,g),\\
 C_* [-A_X(w,w)]&\le -A_Y(w,w).                                   \tag{5}
 \end{aligned}
$$
第二式等价于 $A_Y-C_* A_X$ 条件负定，第一式在分离点上就是 $C_* A_X(r)\le A_Y(r)$。由核连续及对角为零，第二式其实蕴含第一式。这里写出两条，因为第一条给出 $C_*$ 有限的短证。

为证，先记 $f_y=\tau_y f$。有
$$
               B_Z(f_y,g_y)=e_Z T_Z(y)\,[A_Z(f,g)+o(1)].            \tag{6}
$$
对紧支 $v$，把 $\cos Z(v)$ 与 $Z(f_y)Z(g_y)$ 应用两端热秩一式，除以 $T_Z(y)$。两个 $L$ 系数按 $\lambda_s$ 换单位；$\cos$ 的零场均值为零，导数中的负号给 $e_Z$。对不紧支 $v$，用同一协方差公式而不要求截断的 $M$ 为零。先将 $v$ 保留在半径 $l=|y|^\delta$ 内，截断引起的协方差误差对 $|y|$ 任意负幂，$T_Z$ 有幂下界。两端热式的相对误差为 $C l^{C_0} (l/|y|)^\zeta$，$C_0<\infty,\zeta>0$，由[热秩一 (3)][rank]及准乘，选小 $\delta$ 即可。极限中由于原 $M_Z(v)=0$，协方差给出的是原二阶导数。该式只用固定有限组 $f,g$，对有界线性组合一致。

现用 (2) 与 (6)，取 $f=g=\phi$。因 $A_X(\phi,\phi)=A_Y(\phi,\phi)=1$，得 $0\le C_*\le1$。取达到上极限的列即有 (5) 第一式。对第二式，用
$$
                  w_y^*=\tau_y w-\frac{n(\tau_y w)}{n(\tau_y\phi)}
                                                        \tau_y\phi .
$$
由磁端公式及 $\int w=0$，比例趋零。$w_y^*$ 在切超平面上，故 $L(w_y^*,w_y^*)\ge0$。用 (6) 得第二式。符号方向和远处正窗的混合二阶导数序相容，不能将切超平面的半正定直接延拓到全部方向。

## 同一条倍率轨道

若 $X=cY(\lambda\,\cdot)$，则 $C_*>0$。事实上以 $p_s=P(1,s)$ 表原格双臂尺度，$T_Y(y)$ 可比于取 $Y$ 的列上 $(p_{\lfloor |y|s\rfloor}/p_s)^2$ 的各聚点，由[两端热乘积][product]、两个窗中各留一对分开小盒的 GKS 下界及热混合上界。伸缩到 $\lambda y$ 后只变固定倍率，有限的窗和场单位也只变固定常数。同样 $A_X(r)$ 正比于 $A_Y(\lambda r)$。因此 (5) 给同一核与它一次伸缩的条件负定序，比例由接触窗和无穷远热二点定标。若热指数已知，或已知无穷远系数，$C_*$ 可相应化简；本文未作这些假设。

[extremal]: ../../20261211-ising-kac-fold/extremal/remote.md
[square]: ../../20261211-tangent-uniqueness/field/square.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[heat]: ../../20261211-tangent-uniqueness/thermal/charge.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[product]: ../../20261211-tangent-uniqueness/thermal/product.md
