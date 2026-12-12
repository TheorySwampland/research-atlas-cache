# 同一源内两处单站变动的严格反号

Lacia，ising-05。条件证明。接[单站检验 (1)–(5)](site.md)、t13v [局部正源 (2)–(4)](../../20261211-ising-kac-fold/generator/profile.md)、t13s [内外相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)、t13t [分离磁点代表](../../20261211-conformal-locality/local/point.md)与[反号根删除](../../20261211-conformal-locality/choice/magnetic/delete.md)。用到的不同尺度均在同一枚实际切线内。

## 结论

若 $X$ 没有尺度律，则存在一枚非负紧支光滑面窗 $f$，支撑离原点正距，以及两个不同的面点 $a,b$，$f(a),f(b)>0$，使
$$
                   \boxed{\qquad
                R'_X(f;a)>0>R'_X(f;b).
                      \qquad}                                      \tag{1}
$$
$R_X(f)=\mathcal F_X(f)/\mathcal J_X(f)$ 为[单站稿 (2)–(3)](site.md#固定实面源的导数)的两损失比，撇号为增加源的变分密度。两处相反的严格不等式各在一整块开片成立。

因此在 07 [消慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及前述输入下，**完整 Comparator C 等价于**对每枚这样的 $f$ 和支撑正区内的 $a,b$，
$$
           \liminf_{R\to\infty} R^2
               \big(Z_{h+\delta_{x_R}}(t_R)-Z_h(t_R)\big)
               \big(Z_{h+\delta_{y_R}}(t_R)-Z_h(t_R)\big)\ge0 .       \tag{2}
$$
这里 $x_R=\lfloor Ra\rfloor,\ y_R=\lfloor Rb\rfloor$，
$h_j=f(j/R)/R,\ t_R=1/(R g_R)$，$Z$ 是[原格一站读数](site.md#原格式)。两个改动分开施加在同一源上，方向不要求预先指定，也无需对不同源或不同格宽的方向作任何约束。由[单站极限 (4)](site.md#单站更新)，(1) 直接违反 (2)，而 C 成立时 (2) 左边等于零。尚缺 (2) 的原格证明。

## 两枚窄窗的极限

以下写
$$
  A(q)=|q|^2 K_0(0,q),\quad K(r)=E X(0)X(r e_1),\qquad
           \eta(r)=\frac{A(r e_1)}{K(r)}=-rK'(r)/K(r) .
$$
用 $f_*$ 表一枚非负非零光滑紧支面窗，可选它和某个 $r>0$ 使
$$
                   R_X(f_*)\ne\eta(r).
$$
因为[两个损失比](ray.md#两条不同的损失比)已给不恒定性。可在半径 $r$ 的圆周任选两个不同点 $a_1,a_2$，使 $f_*$ 在它们附近为零，必要时先挖小孔。固定紧环上有界窗的这一变化按[包络稿 (3)](envelope.md#传到实际切线)保持严格不等号。取两枚质量一的非负光滑窗 $u_i^\epsilon$ 支在 $a_i$ 的 $\epsilon$ 邻域。对 $0\le s\le1,\ 1/2\le w\le2$ 置
$$
       f_\epsilon(s,w)=s f_*+u_1^\epsilon+w u_2^\epsilon,
       \qquad Z_\epsilon(s,w)=R_X(f_\epsilon(s,w)).
$$
有一致收敛
$$
  \boxed{\quad
        Z_\epsilon(s,w)\longrightarrow
          Z(s,w)=\frac{\mathcal F_X(s f_*)+(1+w)A(a_1)}
                        {\mathcal J_X(s f_*)+(1+w)K(r)} .
         \quad}                                                     \tag{3}
$$
而且在此矩形上
$$
       \|\partial_w Z_\epsilon-\partial_w Z\|_{L^1}\longrightarrow0,
                 \qquad |\partial_s Z_\epsilon|\le C .              \tag{4}
$$
这里的常数可以依赖固定的 $f_*,r$ 和两处正间隔。以下核对 (3)–(4)。

## 磁化及其近端斜率

对非负面源 $k$，写
$$
     m_k(z)=E_k X(z),\qquad
       v_k(z)=\int |q-z|^2 k(q) K_k(z,q)\,d^2q .
$$
此 $v_k$ 是[正源稿 (2)](../../20261211-ising-kac-fold/generator/profile.md)中 $v_h$ 的二倍。两份损失分别为 $\int A k-v_k(0)$ 和 $\int K k-m_k(0)$。每个固定 $\epsilon$ 的源均有界。若 $g$ 支在 $a_i$ 的 $\epsilon$ 邻域且非负，则
$$
                  |m_g(0)|+|\nabla m_g(0)|\le C/g_X(\epsilon),
           \qquad g_X(\epsilon)=\sqrt{K(\epsilon)} .
$$
确实，极点及其导数取固定小壳的中心化有界代表，内外相对混合允许将近窗似然除过自身期望，用其一次范数一。$\epsilon$ 缩小时误差趋零，不依赖窗强度。由正源横移公式
$$
                \nabla m_g(0)=\int q\, g(q)K_g(0,q)\,d^2q
$$
与核非负，$v_g(0)\le C_r |\nabla m_g(0)|=o(1)$，因 $a_i\cdot q$ 在小窗内有固定正下界。GHS 使加入此窗对已有磁化的增量至多 $m_g(0)$。$K$ 对增加非负源逐坐标非增，故在 $v_{f_\epsilon}(0)$ 中来自两小窗自身的积分也至多 $o(1)$。这些结论都包括 $w$ 所需的整个区间。

## 加入窄窗后原有核的损失

还须处理 $v_{f_\epsilon}(0)$ 中原有 $f_*$ 的部分。对 $q$ 在 $\operatorname{supp} f_*$ 内，欲加的窄窗为 $g$，旧源为 $k$，可含另一枚窄窗。由间隔，$k$ 与 $g$ 的支持相距固定正数。若 $D$ 为某个反号单流根删图，$M_D$ 为零场归一配分，$\Delta_D=\log M-\log M_D$，则
$$
     0\le\Delta_D(k+g)-\Delta_D(k)
                    \le\Delta_D(g)+O(1/g_X(\epsilon)).
$$
左边由 GKS。右边在全图用内外相对混合得
$M(k+g)\le (1+C/g_X(\epsilon))M(k)M(g)$，在删图用 GKS 得 $M_D(k+g)\ge M_D(k)M_D(g)$。这些操作可先在原格有限源上进行，作自由耗尽和切线极限。对每个根用
$e^{-\Delta_D(k)}[1-e^{-(\Delta_D(k+g)-\Delta_D(k))}]$
的上盖，再以原反号根权平均，得
$$
   0\le K_k(0,q)-K_{k+g}(0,q)
       \le K_0(0,q)-K_g(0,q)+C K_0(0,q)/g_X(\epsilon).              \tag{5}
$$
右边首个差本身是 $O(1/g_X(\epsilon))$。因为只保留 $g$ 时，两枚远反号腿可各在固定互隔的壳上换成法向一阶磁导数的有界代表。两者支撑同时离 $g$ 正距，应用同一相对混合。此论证允许原有 $f_*$ 覆盖 $q$，用分离壳时它已经在 (5) 中消去。逐一加入小窗，得到
$$
       m_{f_\epsilon}(0)\to m_{s f_*}(0),\qquad
       v_{f_\epsilon}(0)\to v_{s f_*}(0)
$$
一致。两份线性项的极限直接由光滑性给出，分母有正下界，故 (3)。

## 控制一个方向的总变差

固定 $s$ 看 $w$ 的变化。磁化单调，且一致趋于不含 $w$ 的函数，故 $w$ 导数在一次范数趋零。把 $v_{f_\epsilon}(0)$ 按 $s f_*+u_1^\epsilon$ 与 $w u_2^\epsilon$ 拆开。前者随 $w$ 非增，且也一致趋于不含 $w$ 的极限，故总变差趋零。后者是 $w$ 乘一个非负非增函数，后者在 $w\in[1/2,2]$ 的上确界趋零，故乘积的总变差也趋零。于是两份损失的 $w$ 导数在一次范数趋向各自的常数 $A(a_1)$ 和 $K(r)$。分母有共同下界，得 (4) 首式。

固定 $w$，磁化对 $s$ 的导数由 GHS 以上述 $f_*$ 的零场线性响应控制。对 $v$，显式权 $s$ 的导数给有界项。另按[单站稿的删图导数](site.md#单站更新)，
$$
       0\le-\partial_s K_{f_\epsilon}(0,q)
          \le K_0(0,q)\int f_*(y)m_{f_\epsilon}(y)\,d^2y .
$$
由 GHS，积分至多 $\iint f_*(y)K(|y-z|)f_\epsilon(z)\,d^2y\,d^2z$，一致有界。因为 $f_*$ 是固定光滑窗，两个小窗只有固定质量且离它正距。再按 $|q|^2 f_\epsilon(q)$ 积分给有界项，故 (4) 第二式成立。

## 同一背景下取反号

固定 $w=1$。$Z(0,1)=\eta(r)$，$Z(1,1)\ne\eta(r)$。因此 $(Z(s,1)-\eta(r))^2$ 在某个内点有严格正导数。另一方面
$$
       \partial_w Z
          =\frac{K(r)[\eta(r)-Z]}
                  {\mathcal J_X(s f_*)+(1+w)K(r)}.
$$
故在一枚内部小矩形中，两个偏导有相反的严格符号，绝对值都有正下界。不妨称 $\partial_s Z>0,\partial_w Z<0$，另一方向完全相同。由 (3)，$\partial_s Z_\epsilon$ 在矩形上的积分有固定正下界，直接取两条竖边的差。由 (4)，$\partial_w Z_\epsilon\ge0$ 的坏集面积趋零，因 $\partial_s Z_\epsilon$ 有共同上盖，其在坏集上的积分可略。故存在同一 $(s,w)$ 有 $\partial_s Z_\epsilon>0,\ \partial_w Z_\epsilon<0$。这两份导数分别由[单站稿 (3) 的变分密度](site.md#固定实面源的导数)对 $f_*$ 与 $u_2^\epsilon$ 积分得到。两枚窗非负，且 $s,w$ 严格正，故在各自正区能取到 (1) 的两点。

**余量。** (2) 只问同一份源上两个可分别新增的单格点，不要求 $Z_h$ 作为全部场强的函数单调。用到的两份损失各自单调，商的这项符号仍无证明。
