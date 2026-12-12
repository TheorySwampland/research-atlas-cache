# 正场下用小盒重叠严格下盖 GHS 差额

**条件证明，ising-c4-05。** 对全正底面上相距 $r$ 的两枚第一层点 $i,j$，再把第一层任意不含 $i,j$ 的子集 $B$ 钉正，模型同[全正壁](positive.md)。令 $y$ 是 $i$ 正上方的高度 $t$ 点。则对充分大的 $r$ 及 $t\ge C_0 r$，
$$
 \boxed{\qquad
       -\kappa_{3,B}(\sigma_i,\sigma_j,\sigma_y)
                        \asymp r^{-3} t^{-3}g_t .\qquad}            \tag{1}
$$
常数不依赖 $B$。特别，[局部升高的系数](shift.md)满足
$$
  \boxed{\qquad
      c_i(B)-c_i(B\cup\{j\})\asymp |i-j|^{-3} .\qquad}              \tag{2}
$$
上界出自[两次加钉的混差 (4)](shift.md)。这里给严格的同阶下盖。所用输入为本端的[全记录相对影响](oscillation.md)、[全正壁三次](positive.md)，以及 t13s [奇投影](../20261211-tangent-uniqueness/higher/signed.md)、[偶融合](../20261211-tangent-uniqueness/fk/fusion.md)、[全尺度平方泡](../20261211-tangent-uniqueness/higher/bootstrap.md)的候选推导。

## 重叠投影公式

取任意铁磁背景 $\mu$，一枚半宽 $R$、中心 $x$ 的格盒内部保持全部原格键且无场。记 $m_x=E_\mu\sigma_x$。两份独立的背景样本记为 $\sigma,\tau$，$Q_v=\sigma_v\tau_v$。令 $s=\lfloor\delta R\rfloor$，$\delta$ 充分小固定，$r_0$ 足够大时 $s\ge1$。以 $\rho$ 为**全格原零场**在 $Q_s(x)$ 的记录律。用 t13s 的单层磁系数 $\ell(u)$，定义
$$
     T(q)=E_{\rho\otimes\rho}[\ell(u)\ell(v)\mid u v=q]
$$
其中 $u v$ 是逐点积。以 $P_0$ 表 $\rho\otimes\rho$ 的乘积符号边际，有
$$
       \|T\|_\infty\le C/q_s,\qquad
       E_0 T=0,\qquad E_0 T^2\ge c/q_s^2 .                        \tag{3}
$$
最后一项用小盒内重叠符号的算术平均检验。其与 $T$ 的配对为一，因为单点磁荷为一。均值读数的二阶矩至多 $Cq_s^2$，来自平方泡上界。

对只读大盒外的任一双副本变量 $F$，以 $E$ 表背景双样本期望，$\mathcal Q$ 为小盒的重叠符号表。则有
$$
 E[F\mid\mathcal Q=q]-EF=
  \frac{T(q)\operatorname{Cov}(F,Q_x)+
       O\!\left(\delta^\gamma(q_R/q_s) E|F-EF|\right)}
       {1+m_x^2 T(q)+O(\delta^\gamma q_R/q_s)} .                   \tag{4}
$$
分母是 $\mathcal Q$ 的边际相对 $P_0$ 的密度。若有另一个大盒外的中心化变量 $F'$ 与 $F-EF$ 对所有小盒读数的配对相同，则 (4) 误差中的 $E|F-EF|$ 可以直接改为 $E|F'|$。

证明和[换层方片 (4)](patch.md)的方向相反。给大盒壁记录后，两份内样本条件独立。各份内记录相对 $\rho$ 的密度按原格投影分解成一、$\ell(u)$ 乘中心的条件磁化、奇余项、偶余项。相对上盖分别是 $1$、$C g_R/g_s$、$C\delta^\gamma g_R/g_s$、$C\delta^\gamma q_R/q_s$。虽然外图可有场，给大壁后的内核仍为原格指定壁的条件核，故不改这些估计。两份相乘，在给 $uv=q$ 的**原**双记录下积分。恰有一个奇因子时由同时翻号消去。保留两份首奇项，给出 $T(q)$ 乘两枚中心磁化之积；其余非恒定项总误差为 $O(\delta^\gamma q_R/q_s)$。先对外部平均，再乘 $F-EF$ 对外部平均，分别给分母、分子。$m_x^2\le C q_R$，故分母在 $\delta$ 足够小时介于 $1/2$ 和 $2$。这里不以给定 $\mathcal Q$ 后的律替代给出整份小盒自旋后的律。

## GHS 的正方向

现在 $\mu$ 有非负场。记
$$
      U_v=(\sigma_v-\tau_v)/2,\qquad V_v=(\sigma_v+\tau_v)/2,\qquad
                A=U_i U_j,\qquad B'=V_y .
$$
用 $B'$ 区分先前的钉集 $B$。给定全部 $Q$ 后，负域上是双倍耦合的零场 Ising，正域上是双倍场与双倍键的 Ising，两域独立。$E[A\mid Q]$ 随正域增加而非增，$E[B'\mid Q]$ 非减。正域的权重为两域配分之积，满足 FKG 格条件，理由是第一 GKS 与第二 GKS 使每份诱导子图的对数配分超模，取补保持超模。给出部分 $Q$ 后仍然如此。可在有限图做全部运算，硬钉用有限正场极限。于是
$$
    -\tfrac14\kappa_3(i,j,y)=-\operatorname{Cov}(A,B')
      \ \ge\ -\operatorname{Cov}(E[A\mid\mathcal Q],E[B'\mid\mathcal Q]).
                                                                      \tag{5}
$$
这里对 $A$ 只要求其给定**完整**分域后的条件均值单调。独立性给出
$$
 \begin{aligned}
 \operatorname{Cov}(A,Q_x)
       &=\tfrac12\{m_x\kappa_3(i,j,x)-\Gamma(i,x)\Gamma(j,x)\},\\
 \operatorname{Cov}(B',Q_x)&=m_x\Gamma(y,x).
 \end{aligned}                                                       \tag{6}
$$
第一行的第一项非正，由同一分域证明的 GHS。特别两种响应符号相反。若 $i,j,y$ 都在大盒外，且存在 (4) 中的替身满足
$$
          E|A'|\le C_*|\operatorname{Cov}(A,Q_x)|/q_R,\qquad
          E|B''|\le C_*|\operatorname{Cov}(B',Q_x)|/q_R ,           \tag{7}
$$
则 (3)–(5) 直接给
$$
        -\kappa_3(i,j,y)\ \ge\
           c_{C_*} q_R^{-2}\Gamma(i,x)\Gamma(j,x)m_x\Gamma(y,x).
                                                                      \tag{8}
$$
确实把两份 (4) 乘起来，主项积分有 $E_0 T^2$ 的固定份额，右边余项总量至多 $C(C_*\delta^\gamma+C_*^2\delta^{2\gamma})$ 乘两份协方差绝对值之积再除以 $q_s^2$。先取 $\delta$ 小，再用固定倍率比较。$\delta$ 只依赖 $C_*$ 及上游固定常数，故 (7) 中不得预支随 $\delta$ 变坏的常数。

## 全正壁应用

取 $x$ 在 $i$ 正上方高度 $r$，$R=\lfloor r/8\rfloor$。即使 $B$ 任意，
$$
   m_x\gtrsim g_r,\quad \Gamma(i,x),\Gamma(j,x)\gtrsim r^{-3}g_r,
                 \quad \Gamma(y,x)\gtrsim g_t g_r(r/t)^3           \tag{9}
$$
由[全正壁 (1)、(5)](positive.md)。$m_x$ 的下界用原全正壁，再加钉只会升高。

$A$ 的替身取两枚端点分别在半宽 $\lfloor r/8\rfloor$ 半盒外壁上的双样本预测，即分别预测 $U_i,U_j$ 后相乘，再减均值。每份差的上确界至多 $C r^{-3}$，因此 $E|A'|\le C r^{-6}$。$B'$ 的替身是给出以 $i$ 的水平投影为中心半宽 $3r$ 的上半盒侧顶壁后，对 $B'$ 的预测减均值，壁上须给两份原始自旋。[全记录式 (2)](oscillation.md)用于 $y$ 附近完整小盒的预测，给 $E|B''|\le C g_t(r/t)^3$。两替身都只读清洁盒外，均保留与盒内所有读数的配对。因此 (6)、(9) 给出 (7)。将 (9) 代入 (8)，得 (1) 下界。上界可直接用同样两个端盒和 $3r$ 大壁的条件独立，或[两次加钉稿](shift.md)的三次项估计。

[加钉公式](shift.md)中，GHS、$\Gamma^B(i,j)\ge0$ 及各点磁化非负，使三次项、归一化分母变化、二点乘积三项给同号的响应减量。因此
$$
       D_i^B(\sigma_y)-D_i^{B\cup\{j\}}(\sigma_y)
                            \ge -\kappa_{3,B}(i,j,y)/4 .
$$
除以 $L_i(\sigma_y)\asymp t^{-3}g_t$ 再令 $t\to\infty$，得 (2)。对有限小 $r$，分母变化项本身有需要的正下界，使用[全正壁 (5)](positive.md)即可。

## 一个有限片后果

设 $C(A)$ 为[升高稿](shift.md)的第一层面积系数。对边长 $N$ 正方片 $P_N$，
$$
           C(P_N)-c_{\rm pl} N^2 \asymp N\log(2+N) .               \tag{10}
$$
确实，以同一字典序和全平面逐项相减，按 (2) 每个 $i$ 的差与 $\sum_{j\notin P_N,\ j<i}|i-j|^{-3}$ 可比。对称方片的总和是与 $j$ 比较前的一半。位移 $h$ 在 $1\le|h|\le N$ 时出片的起点数与 $N|h|$ 可比，$|h|>N$ 时为 $N^2$。求和即得 (10)。这未证明该对数项的系数有极限。

