# 裂缝平面中近端的相对稳定

**ising-c4-05，条件证明。** 本页给[通量标定](square.md)所需的近端引理。采用[法向正性](normal.md)、[逐图样比较 (1)](../wall.md)、[外读数增量 (3)](../oscillation.md)及 t13s [任意实场相对表 (3)](../../20261211-tangent-uniqueness/box/posterior.md)。下文所有半径为格单位。

固定 $1\le r\ll h\ll v$，记 $X_s=\sigma_{(0,0,s)}/g_s$。允许两种几何。

* 只取上半空间，整个零层给定。
* 取全空间，给定零层中 $Q_{2r}$ 外所有站，并可再给 $Q_{2r}$ 内任意零层站。

给定集合保持相同，只在 $Q_v$ 外改变给定的符号。令 $A$ 为一枚任意递增函数，仅依赖 $Q_{3r}$ 中未给站。第二种几何中要求 $A$ 关于零层镜面对称。以 $\Gamma,\Gamma'$ 表改变前、后的协方差。则
$$
      \boxed{\qquad
       \Gamma'(A,X_h)=(1+O((h/v)^\alpha))\,\Gamma(A,X_h) .
       \qquad}                                                     \tag{1}
$$
允许两边同时为零。常数与 $A$、所给记录及裂缝形状无关，$\alpha>0$ 取全格相对表的幂。

## 外壁似然的有序增量

先假定改变是逐点升高，任意两份可通过共同最大值比较。取大固定数 $K$，以 $\mu$ 表旧律在 $Q_{Kh}$ 的边际，$l$ 为新边际对它的密度。则 $l$ 只读外壁、递增，且
$$
      \|l-1\|_\infty\le C_K(h/v)^\alpha=:\epsilon .
$$
由原格马氏性，外区加非负场时，配分比是给定外壁的递增期望再除以常数。由相对表控制内记录的逐图样密度比。可先改有限位置，再用任意固定实背景的临界边界影响消失。

将 $X_h$ 在自身半宽 $h/8$ 的清洁盒壁上作预测，得递增且一致有界的 $H$，两模型用同一个函数。第一种几何记 $H_*=H$，第二种记 $H_*=(H+\theta H)/2$，$\theta$ 为零层反射。与 $A$ 配对时都可替换 $X_h$，第二种用 $A$ 的对称性。

取半宽 $s=\lfloor h/4\rfloor$ 的半盒侧顶壁 $S$，第二种取上、下两份之并。$S$ 分隔 $A$ 与 $l,H_*$。给出 $S$ 后第二种几何在其外有上下两个独立半空间，因为零层 $Q_{2r}$ 外已经全给。对 $S$ 上每次向上翻站，
$$
      0\le \nabla_i E_\mu[l\mid S]
           \le C\epsilon\,\nabla_i E_\mu[H_*\mid S].
$$
第一种直接对 $l-1$ 用[外读数增量 (3)](../oscillation.md)，$K$ 取足够大。第二种在上壁翻站时，先固定下壁，积分下半空间把 $l-1$ 换成只读上外壁的函数，仍有相同上盖，再对上半空间用同一式。下壁同理。

于是由 FKG 及分隔，
$$
              0\le\operatorname{Cov}_\mu(A,l)
                      \le C\epsilon\operatorname{Cov}_\mu(A,H_*) .
$$
取 $m=E_\mu[lH_*]$。$\Gamma'(A,X_h)-\Gamma(A,X_h)=\operatorname{Cov}_\mu(A,(l-1)(H_*-m))$。第二函数每个单站差的绝对值至多 $C(\epsilon\nabla_i H_*+\nabla_i l)$，因 $H_*$ 有界。再用 FKG 即证 (1)。

## 小片位移协方差

现在取[法向稿 (3)–(9)](normal.md)的格上构形，$B$ 半宽 $r$，$D_0=P\setminus 2B$，$D$ 另含 $2B$ 内互隔的面片。将第 $j$ 片上升 $t$ 层，$1\le t\le r$。写 $\xi$ 为原零层，定义
$$
     K_{hh}(\xi)=\operatorname{Cov}_\xi
     \left(X_h,(E[X_h\mid \xi_D])^{j,t}\right),\quad
     \beta(\xi)=\operatorname{Cov}_\xi(X_r,X_h).
$$
第一个量中，先将 $E[X_h\mid\xi_D]$ 视为 $D$ 图样的函数，再将第 $j$ 片的图样输入改成上升后的自旋。$\operatorname{Cov}_\xi$ 始终用给定完整原零层后的上半空间律。若 $\xi,\xi'$ 只在 $Q_v$ 外不一致，则
$$
  \boxed{\qquad
  \frac{K_{hh}(\xi')}{\beta(\xi')^2}
         =(1+O((h/v)^\alpha))\frac{K_{hh}(\xi)}{\beta(\xi)^2}.
         \qquad}                                                    \tag{2}
$$

证明时先固定上半空间背景，只改变第二函数在未升高区域中的远处输入。考察原 $D$ 预测中第 $j$ 片任一站 $i$ 的有序差。两份其余片内记录取相同值。在给出 $D\setminus\{i\}$ 后，该差为
$$
      2\operatorname{Cov}(\sigma_i,X_h\mid\xi_{D\setminus\{i\}})
             /\operatorname{Var}(\sigma_i\mid\xi_{D\setminus\{i\}}).
$$
分子在第二种几何用 (1)，分母由同一相对表对两种符号的概率分别比较。故两份函数的所有单站有序差在 $1\pm C(h/v)^\alpha$ 以内相乘比较。将第 $j$ 片升高后，余处输入固定，按 FKG 其与 $X_h$ 的协方差保持这个相对界。再固定第二函数改上半空间背景，因其递增且只读 $Q_{3r}$，可用第一种几何的 (1)。$\beta$ 由 (1) 直接处理。整个比较不需要在随片数改变的密度界中保留一致常数。
