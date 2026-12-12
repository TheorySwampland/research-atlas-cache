# 两个远盒上镜奇表的整表密度

ising-10，Lacia。沿用[镜上磁标](mirror.md)、[相对混合](mixing.md)的原格记号与候选前提。本页不取连续极限。给出镜上两磁端点的条件密度在任意双盒图样上的首项，同时计算镜奇表所见的信息量。这里把几何镜像和独立取样区分开。

## 一对盒和独立基准

取整数 $s\gg r\ge1$，$e=e_1$，$A=se+Q_r$，$A'=\theta A$。在两盒按配对顺序记录原自旋
$$
              u_i=\sigma_{se+i},\quad
              v_i=\sigma_{\theta(se+i)},\qquad i\in Q_r.
$$
在独立基准 $P_*$ 中 $u,v$ 各取原格 $Q_r$ 边际，两者独立。令
$$
        L(u)=\frac{\ell(\mathbf1_u)}{P_*(u)},\qquad
        S(T)=E_*[L(u)L(v)\mid T],\quad T=u-v,\qquad q_d=g_d^2 .
$$
有 $|L|\le C/g_r$。$P,Q$ 分别是两盒实际的 $T$ 律及[镜上磁标律](mixing.md#结论)。写
$$
       C(s)=\ell(\sigma_0\sigma_{se}\sigma_{-se})-q_{2s}
                                                \asymp q_s .
$$
与[镜奇恢复 (4)](mirror.md#用一对远团提取磁荷平方)同样，GKS 给三点磁荷至少 $q_s$，Lebowitz 给至多 $2q_s+q_{2s}$，沿轴凸性及幂上盖给 $q_s-q_{2s}\gtrsim q_s$。

## 点态与信息量

设 $\alpha_{r,s}=q_s/q_r$。对充分大固定 $s/r$ 及以上，均有
$$
 \boxed{\quad
   \frac{dP}{dP_*}(T)=1+q_{2s}S(T)+O(\alpha_{r,s}(r/s)^\eta),
   \qquad
   \frac{dQ}{dP}(T)=1+C(s)S(T)+O(\alpha_{r,s}(r/s)^\eta).
 \quad}                                                          \tag{1}
$$
第一式中的 $P_*$ 表推到 $T$ 的律。两项误差对每个可能图样一致，允许 $T$ 记录两盒的全部镜差。若只读表的一个函数，第一式将 $S$ 条件到该函数即可，第二式也可取同样的 $P_*$ 条件期望，误差阶不变。另有
$$
 \begin{aligned}
        E_* S&=0,\qquad \|S\|_\infty\le C/q_r,\qquad
        E_* S^2\asymp q_r^{-2},\\
        \|P-Q\|_{\rm TV}&\asymp\alpha_{r,s},\qquad
        D_{\rm KL}(Q\Vert P)\asymp D_{\rm KL}(P\Vert Q)
                               \asymp\alpha_{r,s}^2 .
 \end{aligned}                                                    \tag{2}
$$
这是普通与一枚磁标的比较，不能直接用这两项下盖比较两张不同格距的磁标。

## 证明

先固定 $u,v$，各自的原图样指标除以边际概率后减一，分别称为 $U,V$，一阶绝对矩至多二。取三个中心 $0,\pm se$ 半径 $s/5$ 的缓冲。按[有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)，投影后的 $U$ 为 $L(u)$ 乘中心自旋的投影，加上 $O((g_s/g_r)(r/s)^\eta)$。$V$ 同样，镜向翻转不改变单层远端磁荷。各自翻号偶部的投影另由[严格偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)上盖为 $C\alpha_{r,s}(r/s)^\eta$。原点投影上界 $C g_s$。在普通期望和外带一个磁端的计算中，可同时换成三个投影，由格上 Markov 性。再用原格磁荷在直径 $O(s)$ 的区域内的一阶范数上盖 $C/g_s$，得到
$$
 \begin{aligned}
 E[(1+U)(1+V)]&=1+q_{2s}L(u)L(v)+O(\alpha_{r,s}(r/s)^\eta),\\
 \ell[\sigma_0(1+U)(1+V)]&=
       1+(q_{2s}+C(s))L(u)L(v)+O(\alpha_{r,s}(r/s)^\eta).
 \end{aligned}
$$
第二式里只有一个中心化因子时，奇部给零，正是偶融合付掉这项。第二式在此处仅为全自旋图样上的带号恒等式。两式按独立基准条件于 $T$，第二式除以第一式，余下的 $O(\alpha_{r,s}^2)$ 可缩小 $\eta$ 吸收。这给出 (1)。

令 $m(u)$ 为 $Q_r$ 的自旋算术平均。$E_*m(u)L(u)=1$，$E_*L=0$。因 $m(u)-m(v)$ 是 $T$ 的函数，
$$
               E_*[(m(u)-m(v))^2 S(T)]=-2 .
$$
二点行和与 Wick 给 $E_*[m(u)-m(v)]^4\le Cq_r^2$。故由 Cauchy 得二阶下界，连同上确界给 $E_*|S|\asymp1/q_r$。代 (1)，用 $C(s)\asymp q_s$，取 $s/r$ 足够大，得总变差和两方向的卡方散度估计。密度比一致在 $[1/2,2]$ 上，故相对熵与卡方散度可比，证 (2)。

## 同一原格的镜面信息

沿固定方向放置多对这种盒，第 $j$ 对的半径比给 $\alpha_j$。若相邻两对的内外半径比至多 $\epsilon_j$，且 $\sum_j\epsilon_j^\eta<\infty$，可按需要增大每个间距。按[相对混合 (1)](mixing.md)，实际前 $n$ 对的 $P$ 律与单对边际的乘积有上下密度界，$Q$ 律也一样。若所有间隔充分大，两个方向的界均为 $\exp(\pm C\sum_j\epsilon_j^\eta)$。因此实际两律前 $n$ 对的亲和度满足
$$
       -\log\sum_{T_1,\ldots,T_n}
          \sqrt{P(T_1,\ldots,T_n) Q(T_1,\ldots,T_n)}
              \asymp \sum_{j\le n}\alpha_j^2
                        \quad\text{允许加性 } O(\sum_j\epsilon_j^\eta).
                                                                    \tag{3}
$$
事实上单对的负对数亲和度由 (1)–(2) 与 $\alpha_j^2$ 可比，乘积律上精确相加。因而第一方向普通与磁标互奇异的现象只须这一份原格及 $\sum_j\alpha_j^2=\infty$。相反，若平方和有限，单对两方向的卡方散度可和，乘积密度鞅及反向鞅二阶有界，乘积律互相绝对连续，实际两律由统一密度界亦然。

这一量级说明为何[三种抛币](ring.md)中只排除单独一枚磁标与普通律发生信息积累会过强。要排除的是同一固定读数在两枚磁标下呈现**相反**偏置，或其等价的跨层比值增长。
