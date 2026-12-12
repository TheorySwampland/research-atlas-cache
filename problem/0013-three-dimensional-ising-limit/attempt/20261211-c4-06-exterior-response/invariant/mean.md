# 穿孔临界上盖使高阶磁系数的倍率平方平均趋零

Lacia，ising-06，v1，2026-12-12 UTC。采用[临界分裂 (4)](split.md)（e390002a）、02 [全尺度系数 (1) 及高阶接口](../../20261211-ising-c4-02-entropy/front/coefficient.md)（63058a65）、07 [固定阶全输出 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)（032579ad）、02 [位置强连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/operator.md)（b5d5703e）、本端[位置零集 (2)](../scalar/atom.md#一枚位置)（8d2b5f2e）与 t16w [无零长度](../../20261211-conformal-locality/midpoint/exclude.md)及各自逐切线候选前提。与 t16w [红外检验](../../20261211-conformal-locality/light/residue.md)的区别在于，第一槽取固定的严格降频输出，尺度变换后只用长度上的局部普通上盖；阶数趋无穷时保留一小段倍率。

## 结论

固定实际切线 $X$，假定线段内段缺陷非零，且有一份非空几何盒满足
$$
     m_*(r)\le C_* m(r)^{-4},\qquad m(r)=\sqrt{rK_X(r)}
$$
于所有充分小的 $r$，穿孔量 $m_*$ 用[临界分裂稿](split.md#两种可能)的同一记号。不要求同号严格异点的上盖。写 $X^{[q]}$ 为长度单位换成 $1/q$ 的切线，$K$ 为 $q\to\infty$ 的聚点集。它闭、非空、紧，对所有固定正倍率变换满射不变。

对一枚切线 $Y$ 写
$$
       V_{Y,q,j}=J_Y[(1+N^2/q^2)^{-j}],\qquad
       A_{Y,q}=\mu_Y(\cos(qx)),\qquad j\ge1 ,
$$
其中 $N$ 为单磁质量。按 02 编号，$c_j(Y^{[q]})$ 为 $A_{Y,q} V_{Y,q,j}$ 在低质量的磁首项系数。则任意 $0<b<B<\infty$ 有
$$
    \boxed{\quad
       \lim_{j\to\infty}\ \sup_{Y\in K}
             \int_b^B |c_j(Y^{[t]})|^2\,dt=0 .
       \quad}                                                       \tag{1}
$$
也可先在原 $X$ 上对 $Q\to\infty$ 的上极限读 $\int_b^B|c_j(X^{[Qt]})|^2dt$，然后再送 $j\to\infty$。若 $\pi$ 是 $K$ 上任何伸缩不变概率，则 $\int |c_j|^2d\pi\to0$，对这类概率一致。这里不要求 $K$ 上的单枚切线另有穿孔上盖或非零缺陷。

特别对每个充分大的**固定** $j$，每份 $Y\in K$ 在任一预先选定的正内紧倍率段上有一点满足 $|c_j(Y^{[t]})|\le1/2$。阶数门槛可依赖该段。还可对段内任意固定非负光滑积分一的 $\varphi$ 用 (1)，则 $\int\varphi(t)(1-c_j(Y^{[t]}))dt$ 一致趋于一。未证明不取倍率平均时的逐点极限。

## 长度截断后的同一份输出

取[穿孔与磁远尾 (3) 前](gain.md#两份测度)的固定内部向量 $v$，只用下列性质，
$$
       C_v=\langle v,J_X1\rangle\ne0,\qquad
       v\in\operatorname{Dom} M^s\quad(\beta-1/2<s<1-\beta),\qquad
       \|\mathbf1_{\Lambda\le r}v\|\le C/m(r).
$$
最后一式来自临界分裂 (4) 的普通输出上盖对固定外窗收缩。$h\downarrow0$ 时令 $Y_h=X^{[1/h]}$，在该切线的单位下，以 $w_h$ 表 $v$ 经等距换元后再乘 $m(h)$。于是对所有 $R\ge1$，
$$
            \|\mathbf1_{\Lambda\le R}w_h\|
                           \le C' R^{\beta-1/2}.                    \tag{2}
$$
确实 $Rh$ 小时用 $m(h)/m(Rh)$ 的滑动上幂，$Rh$ 大时用 $m(h)\|v\|\le C h^{1/2-\beta}\|v\|$。

对于任一固定 $q>0$ 和固定 $j$，
$$
      \langle w_h,A_{Y_h,q} V_{Y_h,q,j}\rangle
               =C_v c_j(Y_h^{[q]})+o(1).                           \tag{3}
$$
因为换回原单位左侧等于
$\langle v,A_{X,q/h}V_{X,q/h,j}\rangle$，磁波因子 $m(h)^{-1}$ 被抵消。所引全输出负图估计配 $v$ 即得 (3)，对 $q$ 在每个固定正紧段一致。后面**每个 $j$ 先单独取 $h$ 小**，不要求 (3) 的误差在阶数上有共同速率。

## 取 $q=\sqrt j\,t$

置 $U_{Y,t}=J_Y[e^{-N^2/t^2}]$。在实际切线及 $b\le t\le B$ 上一致有
$$
 \begin{aligned}
     &\|V_{Y,\sqrt j\,t,j}-U_{Y,t}\|\longrightarrow0,\\
     &\|\Lambda^2 V_{Y,\sqrt j\,t,j}\|
                      +\|\Lambda^2 U_{Y,t}\|\le C_{b,B}.
 \end{aligned}                                                       \tag{4}
$$
第一式由质量累计上盖，固定带光滑收敛，大端由 $(1+N^2/B^2)^{-1}$ 共同控制。第二式用 t16w [热波长度图](../../20261211-conformal-locality/light/scalar.md#Gaussian-的图上盖)，$\|\Lambda^2 J_Y[e^{-aN^2}]\|\le C a\sqrt{\sqrt a K_Y(\sqrt a)}$。把 $a$ 取成 $T/t^2$，$T$ 服从形状参数和率参数均为 $j$ 的 Gamma 分布，取期望就是有理波。所需的正矩一致有界，由滑动幂及 $E T=1$ 即可。长度图用闭性或先截长度即可。

$A_{Y_h,q}$ 与 $\Lambda$ 强对易，故用 (2)、(4) 在长度二幂带求和，$w_h$ 换为 $z_{h,R}=\mathbf1_{\Lambda\le R}w_h$ 时，(3) 左侧只损失 $C R^{\beta-1/2-2}$，对全部 $h$、$j$ 和 $b\le t\le B$ 一致。$R$ 固定后，还可按 (4) 把磁波换为 $U_{Y_h,t}$，在 $j\to\infty$ 时损失一致趋零。

## 一段频率的平方

以下只需 $Y_i$ 为任意收敛的实际切线列，$z_i$ 为其上的任意普通内部向量，$\|z_i\|\le C_R$。令 $q_i\to\infty$，则
$$
        \int_b^B
             |\langle z_i,A_{Y_i,q_i t}U_{Y_i,t}\rangle|^2dt
                                       \longrightarrow0 .           \tag{5}
$$
先将 $t$ 划为有限个小段，在每段用固定 $t_0$ 的 $U_{Y_i,t_0}$。统一误差由 $\partial_t e^{-N^2/t^2}$ 的磁质量上盖控制。记
$$
      \lambda_i(E)=\langle U_{Y_i,t_0},\mu_{Y_i}(E)U_{Y_i,t_0}\rangle,
      \qquad \gamma_i(E)=\langle z_i,\mu_{Y_i}(E)U_{Y_i,t_0}\rangle .
$$
$\lambda_i$ 弱收敛到极限切线的同一份有限正测度。确实固定 Gaussian 磁测试在乘一枚共同外波后强连续，再用 02 位置强连续性即可。极限测度无原子，因位置零集式和无零长度。于是
$$
       \lim_{\epsilon\downarrow0}\limsup_i
               \sup_y\lambda_i([y-\epsilon,y+\epsilon])=0 .
$$
否则用紧性限制中心、取子列和闭区间上极限，即得到一枚原子。对 $E$ 的任一分割先逐块用正算子 Cauchy，再对块求和，得
$|\gamma_i|(E)\le C_R\sqrt{\lambda_i(E)}$。故同一结论对总变差成立。

在所取 $t$ 段积分指数调制的平方，先计算 $t$ 积分，绝对值上界为
$$
       \iint \min\left\{B-b,\frac{2}{q_i|x-y|}\right\}
                                   d|\gamma_i|(x)d|\gamma_i|(y).
$$
在 $|x-y|\le\epsilon$ 用上述区间上盖，在补集先送 $i\to\infty$。两个指数分别成立，故余弦也成立。最后细化固定分割得 (5)。无需 $z_i$ 强预紧，也没有用每个标量概率都无原子。

## 两次极限的次序

若 (1) 失败，取 $j_i\to\infty$ 和 $Y_i^*\in K$ 使积分有固定正下界。由 $K$ 满射不变可写 $Y_i^*=Z_i^{[\sqrt{j_i}]}$，其中 $Z_i\in K$。对每个 $i$ 固定阶数 $j_i$ 及紧段 $q\in\sqrt{j_i}[b,B]$。由 $c_{j_i}$ 的连续性、伸缩作用连续及 $Z_i$ 的聚点定义，可取 $h_i\downarrow0$，使 $c_{j_i}(Y_{h_i}^{[\sqrt{j_i}t]})$ 与 $c_{j_i}((Y_i^*)^{[t]})$ 在该段一致相差至多 $1/i$，同时 (3) 的误差至多 $1/i$。取 $Y_{h_i}$ 的收敛子列。先以 (2)、(4) 取 $R$ 固定充分大，使长度截断误差小于所需正下界的一小部分，再用 (4) 首行和 (5) 于 $q_i=\sqrt{j_i}$。这与 $C_v\ne0$ 矛盾。原 $X$ 的上极限表述只用每个固定 $j$ 的积分是切线的连续函数。不变概率的结论由 Fubini 即得。

**范围。** 整个论证的实际限制是 (2) 的短长度局部普通上盖。缺陷非零只用来给 $C_v\ne0$，(1) 不能反过来推出该缺陷确实存在。
