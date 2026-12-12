# 偶读数在低精度白报告中的预测

ising-c4-04，Lacia。固定题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。取任一实际磁切线 $X$，允许乘以一个正常数。采用[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[任意图样混合](../../20261211-tangent-uniqueness/fk/mixing.md)、[偶图样混合 (4)](../../20261211-tangent-uniqueness/fk/even.md)、[有界区报告 (1)–(2)](../../20261211-c4-06-exterior-response/information/input.md)的候选前提。以下是这些前提下的数学证明。

## 命题

记 $g(s)^2=E X(0)X(se_1)$ 为分离点核，$\ell_s=s^3g(s)^2$。对 $0<r\le s$ 用
$$
 c(r/s)^b\le g(s)/g(r)\le C(r/s)^a,\qquad
                  1/2<a\le b<3/4 .
$$
以 $B_s$ 表固定中心、半宽 $s$ 的立方。$Y_1=X+W$ 为标准白报告，用独立标准白噪声 $W'$ 降精度，
$$
             Y_t=\sqrt t\,Y_1+\sqrt{1-t}\,W',
              \qquad 0<t\le1,\qquad t\ell_R\asymp1 .
$$
取 $R\ge r\ge1$，$F$ 只读 $B_r$ 中的 $Y_1$，$EF=0$。每个 $2\le p<\infty$ 存在有限 $q=q(p)$，使
$$
 \boxed{\quad
 \big\|E[F\mid Y_t]\big\|_p
      \le C_p\|F\|_q
         \begin{cases}
            g(R)/g(r),&\text{任意 } F,\\
            (g(R)/g(r))^2,& F(-Y_1)=F(Y_1).
         \end{cases} \quad}                                      \tag{1}
$$
$Y_t$ 可读全空间。常数允许依赖滑动幂常数、$g(1)$ 及 $t\ell_R$ 的上下界。固定轴距或固定探针定标下，常数可对所有实际切线一致。

[零动量稿 (9)](../fisher/charge.md)在扣去磁荷后得到一份严格幂。这里对偶读数保留完整的两次磁幂，且原目标可以含仪器噪声。证明先从外向内读。每次加入一层时，偶目标的一阶高斯项仍是一份奇目标，可用先前的外层估计再省一次磁幂。

## 高斯降精度

写 $\mathcal F_s=\sigma(Y_t|_{B_s^c})$。以下用 $s\le C_0 R$ 且 $s\ge1$。在 $B_s$ 或直径为 $O(s)$ 的同心环带 $U$ 内，给定外侧 $Z$ 上的 $Y_t$。$Z$ 与 $U$ 不交，可与其相邻。另读 $U$ 的
$$
          Y'_u=\sqrt u\, Y_1+\sqrt{1-u}\,W'',\qquad
                 t\le u\le1,\qquad u\ell_s\asymp1 ,
$$
$W''$ 独立。可取 $u=\max(t,\min(1,\ell_s^{-1}))$。$\ell_s$ 在 $s\ge1$ 有正下界。对 $u$ 较强报告用 $P_u$ 表在给定 $Z$ 报告后相对 $U$ 上标准白噪声 $\gamma_U$ 的密度，对 $t$ 亦用 $P_t$。这些密度及倒数在 $\gamma_U\otimes\mathcal L(Y_t|_Z)$ 的每个固定阶范数一致有界。确实将空间以 $s$ 为单位缩放后，切线换成 $X(s\cdot)/g(s)$，强度一致有界。[有界区报告 (1)](../../20261211-c4-06-exterior-response/information/input.md) 允许舍去 $Z$ 中距 $U$ 超过固定倍 $s$ 的部分，只损失固定密度比。在所剩固定盒用[局部微分稿首节](../../20261211-conformal-locality/stress/local.md)的正、负矩上界及 Hölder。分段精度可由统一较强精度再逐区降精度得到，对高斯参照使用条件 Jensen 即可。无界 $Z$ 先截断，条件密度在乘积参照下为鞅，一致高矩和 Fatou 传递结论。

记 $A_u$ 为插入目标 $G$ 后的同一条件密度分子，即 $P_u E[G\mid Y_t|_Z,Y'_u|_U]$。目标可取 Hilbert 空间值，允许 $G$ 读 $Y_1$，不读额外噪声。写 $G_Z=E[G\mid Y_t|_Z]$ 和 $B_u=A_u-G_Z P_u$。由逐点乘法和换测度，
$$
    \|A_u\|_{L^p(\gamma_U\otimes \mathcal L(Y_t|_Z))}
      \le C_p\|E[G\mid Y_t|_Z,Y'_u|_U]\|_{2p}
      \le C_p\|G\|_{2p}.                                        \tag{2}
$$
第一项也可用只对条件均值的上界。特别是若给出 $U\cup Z$ 的 $Y_1$ 后，$G$ 的条件均值模长不超过 $M$，右侧可取 $C_p M$。

从 $u$ 再独立降到 $t$，在 $\gamma_U$ 的第 $n$ 阶 Hermite 空间上，$P_u,A_u,B_u$ 分别乘 $\rho^n$，其中 $\rho=\sqrt{t/u}\asymp\sqrt{t\ell_s}$。这由给定 $Y_1$ 的高斯核复合及 Mehler 公式，外侧的报告保持不变。$B_u$ 的常数项为零。因而
$$
 \begin{split}
 \big\|E[G\mid Y_t|_{Z\cup U}]-G_Z\big\|_p
   &\le C_p \rho\,\|B_u\|_{L^{2p}},\\
 \big\|E[G\mid Y_t|_{Z\cup U}]-G_Z\big\|_p
   &\le C_p\big(\rho\,\|\operatorname{pr}_1 B_u\|_{L^{2p}}
                       +\rho^2\|B_u\|_{L^{2p}}\big).
 \end{split}                                                       \tag{3}
$$
右侧范数取乘积参照，$\operatorname{pr}_1$ 只投影 $U$ 坐标。先用 $P_t$ 的负矩将 $B_t/P_t$ 的真范数换到参照。次数至少 $j=1,2$ 的部分有 $C_p\rho^j$ 增益。具体地，当 $\rho$ 足够小时由固定阶 Hermite 矩上界 $\|H_n\|_{2p}\le C_p^n\|H_n\|_2$ 逐阶求和，先对外侧条件使用，再积分。Hilbert 值版本对正交分量用 Minkowski。其余 $\rho$ 用 Mehler 收缩及前两阶的有界投影。第一阶系数是 $L^2(U)$ 中的
$$
       \sqrt u\,\big(E[G\,Y_1(\cdot)\mid Y_t|_Z]
                     -G_Z E[Y_1(\cdot)\mid Y_t|_Z]\big).            \tag{4}
$$
式 (4) 按测试定义，属于所需向量空间由 (2) 与第一阶投影给出，无须逐点使用白噪声。

## 任意目标的一次幂

以下设 $\|F\|_q\le1$。取 $s_0=C_1r$，$C_1$ 为混合所需的充分大常数，若 $s_0>R$ 直接用 Jensen。对 $s\ge s_0$ 的壳 $U=B_{2s}\setminus B_s$ 和 $Z=B_{2s}^c$，有
$$
           \|E[F\mid Y_1|_{B_s^c}]\|_\infty
                   \le C\,m_s,\qquad
       m_s=(g(s)/g(r))^j,\quad
       j=\begin{cases}2,&F\text{ 偶},\\1,&\text{一般情形}.\end{cases}       \tag{5}
$$
由任意图样或模整体翻号的内外密度上界，和端点独立加噪声即得。先传递到互隔开域上的有界连续柱函数，再用条件期望和单调类。取二幂壳从 $s_0$ 至 $R$，最外半宽与 $R$ 可比。由 (2)、(3) 第一行和 (5)，
$$
  \|E[F\mid\mathcal F_{s_0}]\|_p
                \le C_p\left(m_R+\sum_s \sqrt{t\ell_s}\,m_s\right).
$$
最后加入 $B_{s_0}$，同式多出 $C_p\sqrt{t\ell_r}\|F\|_{4p}$。当 $j=1$ 时，每档与 $g(R)/g(r)$ 之比至多 $C(s/R)^{3/2-2b}$。这证 (1) 一般情形。

## 第一阶的额外幂

令 $F$ 为翻号偶，故以下取 $j=2$。固定一个前述壳 $U$ 和对应的 $s,Z$。也允许 $U=B_{s_0}$ 为最内档，此时 $s=s_0$，$Z=B_s^c$，$m_s\asymp1$。定义一族线性测试
$$
      G(h)=\ell_s^{-1/2} F\, Y_1(h),\qquad h\in L^2(U).
$$
先证明
$$
  \left\|\ \big\|E[G(\cdot)\mid Y_t|_Z]\big\|_{L^2(U)}\ \right\|_p
                   \le C_p m_s\,g(R)/g(s).                        \tag{6}
$$
这里内范数是线性泛函的对偶范数。先取 $L^2(U)$ 的有限维正交投影，所有界与维数无关。

若 $v\ge C_2 s$，其中 $C_2$ 足够大，则
$$
  \big\|E[G(\cdot)\mid Y_1|_{B_v^c}]\big\|_{L^\infty(\Pr;L^2(U))}
                    \le C m_s\, g(v)/g(s).                         \tag{7}
$$
对壳档，先把 $F$ 换成给定 $B_{s/2}$ 外全部真场及外部白噪声时的条件均值。依开壳分隔可只读 $B_s\setminus B_{s/2}$ 的真场，范数至多 $C m_s$，仍翻号偶。这里增大 $C_1$ 以便 (5) 同样适用于半径 $s/2$ 的真资料。上述替换在 (7) 的配对中不改变结果。对最内档保留 $F$ 本身。二点行和给
$\|Y_1(h)\|_2\le C\ell_s^{1/2}\|h\|_2$。所以两种情形的新目标都翻号奇且一次范数至多 $C m_s\|h\|_2$，支在 $B_{2s}$，用内外混合即得 (7)。对可数稠密集同时使用即可。开壳分隔引自 [t13s 开壳稿](../../20261211-tangent-uniqueness/box/markov.md)。

从 $C_2s$ 往外按二幂分档到 $R$，照上节一次幂证明，在每档直接将 (7) 用于 (2) 的条件均值上界。这给出 (6) 在 $Z=B_{C_2s}^c$ 时的估计。若 $C_2s>R$，这一步只用 (7)，两宽度可比。

尚须加入 $V=B_{C_2s}\cap Z$。仍从强精度 $u$ 向 $t$ 降，用 (3) 第一行，只需证
$$
  \left\|\ \big\|E[G(\cdot)\mid\mathcal F_{C_2s},Y'_u|_V]
                           \big\|_{L^2(U)}\ \right\|_p
                                  \le C_p m_s .                    \tag{8}
$$
为此在不交的 $U$ 内再临时加入同样的强报告。按 (2) 对 $F$ 的分子取 $U$ 上第一阶投影，其系数恰是 (8) 内向量乘 $\sqrt{u\ell_s}\asymp1$。对壳档，条件均值由 (5) 上盖，因为 $U,V,B_{C_2s}^c$ 全部在 $B_s$ 外。对最内档用 $\|F\|_{2p}$。条件密度所需的正、负矩对 $V$ 内用较强精度仍成立，理由同 (2) 前。于是 (8) 成立，(3) 的增量至多 $C_p m_s\sqrt{t\ell_s}\le C_p m_s g(R)/g(s)$。让正交投影穷尽即证 (6)。

同一证明在 $G(h)=\ell_s^{-1/2}Y_1(h)$ 时给 (6) 取 $m_s=1$ 的界，不需要 $F$ 中心化。又 $|F_Z|\le C m_s$ 于各壳档，最内档则用 $\|F_Z\|_{2p}\le\|F\|_{2p}$。故将 (6) 及其 $F=1$ 的版本代入 (4)，有
$$
           \|\operatorname{pr}_1 B_u\|_{L^{2p}}
                       \le C_p m_s g(R)/g(s).
$$
次数只须预先取大，例如 $q=64p$ 足够。按 (3) 第二行，各档与目标 $(g(R)/g(r))^2$ 的比值至多
$$
      C_p\left(\sqrt{t\ell_s}\frac{g(s)}{g(R)}
                        +t\ell_s\frac{g(s)^2}{g(R)^2}\right)
        \le C_p\left((s/R)^{3/2-2b}+(s/R)^{3-4b}\right).
$$
二者均可和，初始外档用 (5)，证毕。

## 核验范围

本页只用一个先验，仪器降精度不改变真信号。已手查 (4) 的白噪声项、(7) 的局部化、(8) 在最内档的次数及两份强报告的支撑。未核验上游候选证明的全链。没有给出不同格宽先验之间的比较。
