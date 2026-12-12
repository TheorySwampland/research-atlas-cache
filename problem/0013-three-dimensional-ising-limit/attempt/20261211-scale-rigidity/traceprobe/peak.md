# 任意有限精度的连续磁峰配对

用[单点噪声扣除 (1)–(3)](noise.md)、[两根靠拢 (1)–(3)](collision.md)、[逐位置三次项 (1)–(6)](excess.md)及其候选输入。$D$ 固定有界，$0\le b\le1$ 确定可测，$Y=\sqrt{t b}\,\xi+W$，$M_F=E[F\mid Y]$。对一枚实光滑紧支磁窗 $g$ 写
$$
      B_t^g=\mathscr P_{t b}\xi(g),\qquad
      q_t^g=E[\xi(\cdot)B_t^g],\qquad
      H_t^g=B_t^g-t\xi\!\left(b(Kg-q_t^g)\right).
$$
$K$ 作算子时为同名面二点核的卷积，$A$ 取 $\xi$ 或 $V$。以下不假定 $K$ 纯幂，最后一节另行说明该情形。

## 连续配对

存在连续核 $J_{A,t}(x,z)$，使
$$
 \boxed{\begin{aligned}
      E[A(f)H_t^g]&=\iint f(x)g(z)J_{A,t}(x,z)\,dx\,dz,\\
      J_{A,t}(x,z)&=
       E\left[N_A(x)
          \left(N_\xi(z)-t M_{\xi(b K_z)}\right)\right],
              \qquad K_z(y)=K(|y-z|).
 \end{aligned}}                                                     \tag{1}
$$
第二行的 $M_{\xi(b K_z)}$ 由下节定义的后验极限计算，不要求原场中 $\xi(b K_z)$ 是二次读数。在任意 $0\le t\le T<\infty$ 上，
$$
 \boxed{\quad \sup_{x,z}|J_{A,t}(x,z)|\le C_{D,T}t^3,\qquad
       \sup_{x,z}|\partial_t^m J_{A,t}(x,z)|\le C_{D,T,m}
                          \quad(m\ge1).\quad}                      \tag{2}
$$
各阶导数均连续，含 $t=0$ 的单侧极限。用任意两枚固定形状的光滑概率窗分别趋向 $x,z$，即使 $x=z$ 且宽度不同，所有固定阶精度导数也同时趋于上式，在各紧集一致。

## 两次正交与卷积

普通磁窗 $u$ 满足
$$
                   \|M_{\xi(u)}\|_2
                       \le\sqrt t\,\|\sqrt b\,K|u|\|_2 .          \tag{3}
$$
确实在格上以精度为时间，后验均值的鞅等距将平方范数写为各站后验协方差平方乘位置权的积分。按[共同实场二点上盖][odds]，被积项以同站零场二点卷积 $|u|$ 上盖，按[共同配对稿](joint.md#导数在完整报告上的逼近)传到有界面窗，再二次逼近即可。$K$ 在二维局部属于 $L^{4/3}$，因为 $2\beta<3/2$。在固定 $D$ 上，Young 不等式给
$$
             \|\mathbf1_D K(\mathbf1_D |u|)\|_2
                  \le \|K\|_{L^{4/3}(D-D)}\|u\|_{L^{4/3}(D)} .
$$
所以 (3) 左边在 $D$ 上的面积 $L^{4/3}$ 输入有唯一连续延拓。$b K_z$ 正属于该空间，其范数对 $z$ 一致有界，并按 $z$ 连续。由此得到 (1) 中的后验及其 $C_D\sqrt t$ 上盖。

用[噪声扣除稿](noise.md)的 $j_A^f$。对任意面报告窗 $h$，由 $W(h)=Y(h)-\sqrt t\,\xi(\sqrt b\,h)$，
$$
        E[W(h) M_{\xi(g)}]
                =\sqrt t\int h(y)\sqrt{b(y)}\,(Kg-q_t^g)(y)\,dy .
$$
故先从第一端扣去噪声，再对第二端也扣，
$$
 \begin{aligned}
   E[A(f)H_t^g]
      &=E[N_A(f) M_{\xi(g)}]\\
      &=E[N_A(f)(N_\xi(g)-t M_{\xi(bKg)})] .
 \end{aligned}
$$
最后一式用 $N_A(f)$ 对 $Y(\sqrt b\,Kg)$ 正交。固定光滑 $f,g$ 时各窗口都可在普通二次空间中使用。再由 (3)、[单点噪声扣除 (2)](noise.md)的二次连续性和向量积分得到 (1)，以及 (2) 的第一项。这里的两次扣除只是在配对中去掉一份显式反馈，对原始磁窗并未要求任何正则化时间导数存在。

## 保留精度导数

固定 $1/2<\gamma'<\gamma<\min(\alpha,2-2\beta)$，写
$$
       k_*(r)=K(r)(1\wedge r)^{\gamma'},\qquad
       K_*g(y)=\int k_*(|z-y|)g(z)\,dz .
$$
对 $g\ge0$，扣去反馈后的两份密度有以下加强，$s>0$ 为高度，$d=|x-y|$，
$$
 \begin{aligned}
 \big|\partial_t^m\mu_{H_t^g}(x,s,y)\big|
    &\le C_{D,T,m}\, b(y) (K_*g)(y)
       \,s k_0(\sqrt{d^2+s^2})(1\wedge\sqrt{d^2+s^2})^{\gamma'},\\
 \big|\partial_t^m\nu_{H_t^g}(x,y)\big|
    &\le C_{D,T,m}\, b(y) (K_*g)(y) k_0(d)(1\wedge d)^{\gamma'} .
 \end{aligned}                                                       \tag{4}
$$
各取 $m=0$ 时可再乘 $t^3$。这是[逐位置三次稿 (4)–(5)](excess.md)在格上保留[两根靠拢 (3)](collision.md)的两个独立因子。具体对 $C_i$ 展开 $g$ 中每个站 $o$ 的贡献，$E[C_i(L-1)]$ 每项多付 $(1\wedge((1\vee|i-o|_\infty)/n))^{\gamma'}$ 和镜奇两根的 $\rho^{\gamma'}$。第一因子连同零场二点和 $g$ 的非负格权求和，极限上盖为 $C K_*g$，近处可先按面内二点行和截去。第二因子在近面窗宽度趋零后给第一行的距离幂，两腿都取零高度则给第二行。多阶精度差分以同一方式传递，外面的一次 $t$ 用乘积法则。对有号 $g$ 按正负窗口分解，右侧换为 $K_*|g|$。这里分解可先在固定紧支上用非负光滑窗口逼近，或格上直接按各站取绝对值。

用[正高度稿 (2)](flow.md)的全高度积分及[位置矩 (2)](../screen/moment.md)，按[噪声扣除稿 (3) 之后](noise.md#磁窗与单腿)的同一可积上盖，对任意两面窗有
$$
  \left|\partial_t^m E[A(f)H_t^g]\right|
     \le C_{D,T,m}
       \int_D (K_*|f|)(y)(K_*|g|)(y)\,dy
     \le C'_{D,T,m}\|f\|_1\|g\|_1 .                                \tag{5}
$$
$K_*|f|$ 表先取绝对值后卷积。最后一式只用 $2\beta-\gamma'<1$。因此对全部磨光有统一的各阶精度导数上盖。固定 $t$ 已有位置紧集上一致收敛，由一阶界得 $t$ 紧区间上一致收敛。再用下一阶的差商误差和归纳，依次传递各阶导数。得 (2)，并未从单个位置上弱星收敛的密度直接取对角值。

## 窄窗判据的适用点

若 $K(d)=d^{-2\lambda}$，则 $R=V-\lambda\xi$ 与整面线性磁窗正交。这时[单峰稿](../screen/square.md)的读数在任意固定精度都有
$$
 \boxed{\quad
 \lim_{h\downarrow0} E[M_{R(\phi_h^x)}M_{\xi(\phi_h^x)}]
           =J_{V,t}(x,x)-\lambda J_{\xi,t}(x,x).
             \quad}                                                \tag{6}
$$
该极限从三次或更高阶开始，所有固定阶精度导数可先取极限再求导。特别首个非零项的系数可用[微弱检出 (1)](../screen/detect.md)和[单峰稿 (4)–(5)](../screen/square.md)的共同碰撞上盖。若二点不具此性质，(1)–(5) 仍控制扣除线性反馈后的部分，原始配对另有[逐位置三次稿末段](excess.md#自身磁峰)的第一行，未把该行当作有限的同点极限。上述结论也未给出 (6) 的符号。

[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
