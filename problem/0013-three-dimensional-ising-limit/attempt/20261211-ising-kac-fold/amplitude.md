# 有号小区的误差按绝对场的实际磁荷平方计费

取三维最近邻零场临界自由格。实场 $h$ 支在 $B_r(o)$。记 $W_h=e^{h\cdot\sigma}/E e^{h\cdot\sigma}$，
$$
                  c=\ell(W_h),\qquad a=\ell(W_{|h|}).
$$
可允许部分场强无穷，此时用相应的同号或异号钉值。由 FKG 有 $|c|\le a$。本页将[单组屏蔽 (3)](extremal/screen.md)的剩余项从最大整盒的代价 $1/q_r$ 降为 $a^2$，因此允许一组中只有极少标记或任意微弱的剂量。用[索引](INDEX.md)的记号及输入。

## 结论

$d=|o|_\infty\ge C r$。任给一份有限场，
$$
    b(h)=\lim_{|z|\to\infty}
              \frac{\Gamma_h(0,z)}{G(0,z)}
$$
满足某个固定 $\eta>0$ 下的
$$
 \boxed{\qquad
     1-b(h)=G(0,o)c^2
                     +O\!\left(q_d a^2(r/d)^\eta\right).
 \qquad}                                                         \tag{1}
$$
特别地同号场在足够大**固定**距离倍率上便有 $1-b(h)\asymp q_d a^2$，不要求 $g_r a$ 有正下界。净磁荷为零的有号场只有上盖 $1-b(h)\le C q_d a^2(r/d)^\eta$，不声称损失恰为零。

## 小区外缘的接线

对每个作用站 $i$ 添一枚叶，叶键为 $|h_i|$，全部叶记为 $U$。叶自由时原边际不变，固定叶到对应符号正好施加 $h$。令 $V$ 为 $B_{Lr}(o)$ 的完整界面，$L$ 充分大固定。两组 $U,V$ 分别接成点后的零场二点记为 $D$。则
$$
                    D\le C_L g_r a,\qquad D\le1/4 .               \tag{2}
$$
这里只在第二个结论中先选 $L$，第一个结论不要求常数对 $L$ 一致。

先只接叶，得到一枚鬼点 $b$。该零场图上以 $Q$ 记二点，则 $Q(b,w)=E_{|h|}\sigma_w$，由定义 $Q(b,w)/G(o,w)\to a$。任取 $x\in V$，在 $x$ 周围半径 $Lr/4$ 的完整盒应用[任意外图二访式 (4)][extend]，两外点取 $b,w$，有
$$
            Q(b,x)Q(w,x)\le C q_{Lr} Q(b,w).
$$
由 GKS，$Q(w,x)\ge G(w,x)$。令 $w$ 趋无穷，得 $Q(b,x)\le C q_{Lr} a$。这里可先在有限宿主使用估计，再耗尽，最后送 $w$ 至无穷，鬼点的有效键不需一致下界。

将 $V$ 用固定多个半宽 $s\asymp Lr$ 的小盒 $J$ 覆盖，比例常数取得使每个小盒都有[任意外图单端 (3)][sector]所需的完整缓冲，仍避开全部加边。取 $x\in J\cap V$，钉正 $J$ 在 $b$ 引起的磁化至多
$$
                    C Q(b,x)/g_s\le C g_{Lr} a.
$$
由 GHS 对各小盒相加，得到 $D\le C g_{Lr}a$。又 $a\le C/g_r$ 且 $g_{Lr}/g_r\le C L^{-\alpha}$，覆盖数与局部常数不依赖 $L$，所以 (2) 成立。小盒离散取整可先增大固定 $L$。

## 分别投影奇、偶两部分

写 $W_{\rm e}=(W_h+W_{-h})/2$，$W_{\rm o}=(W_h-W_{-h})/2$。置
$$
      F_{\rm e}=E[W_{\rm e}-1\mid\sigma_V],\qquad
      F_{\rm o}=E[W_{\rm o}\mid\sigma_V] .
$$
则
$$
       \|F_{\rm o}\|_\infty\le Cg_r a,\qquad
       \|F_{\rm e}\|_\infty\le C q_r a^2 .                         \tag{3}
$$
第一式把 $U,V$ 作为两枚站集，在添叶图上直接用[两组赔率 (3)][odds]，其参数就是 (2) 的 $D$。第二式用[模整体翻号的图样 (4)][even]，因为在叶图上固定对应图样及其反号的并事件，给原图的归一权正是 $W_{\rm e}$。这对有号图样成立，未把所有叶固定为同一符号。无穷强叶键可以取极限。

最近邻隔断保证对充分远的读数可先投到 $V$，有 $\ell(F_{\rm o})=c$。由[远端响应 (2)][charge]，得到
$$
      E_h\sigma_0=G(0,o)\big(c+O(a(r/d)^\eta)\big).
$$
另一项只读 $F_{\rm e}$。将 $F_{\rm e}$ 与 $\sigma_0$ 分别投到各自半径 $d/4$ 的界面。前者用[任意偶图样 (1)][fusion]和 (3) 得上确界 $C q_d a^2 (r/d)^\eta$，后者至多 $C g_d$。两个界面乘积的磁荷绝对值至多相应一次范数的 $C/g_d$ 倍。因而
$$
        |\ell(\sigma_0 W_h)-1|\le C q_d a^2 (r/d)^\eta .
$$
用 $b(h)=\ell(\sigma_0 W_h)-c E_h\sigma_0$ 即得 (1)。

## 与极疏多组的关系

在[屏蔽乘积 (4)–(7)](extremal/dichotomy.md)的几何中，若将第 $j$ 组改成任意 $h_j$，$a_j=\ell(W_{|h_j|})$，则通常所需的单组余项可换成 $C q_{d_j}a_j^2(r_j/d_j)^\eta$。特别对同号组，只须 $d_j/r_j$ 大于固定门槛就能控制该组真实损失。合并不同组仍要另外控制跨组误差。不能从单组式 (1) 直接省掉组间隔。该式也说明若要用有号图样比较两种倍率，必须区分净磁荷消去和实际绝对剂量很弱这两种情形。

[extend]: ../20261211-tangent-uniqueness/harnack/extension.md
[sector]: ../20261211-tangent-uniqueness/box/sector.md
[odds]: ../20261211-tangent-uniqueness/box/posterior.md
[even]: ../20261211-tangent-uniqueness/fk/even.md
[charge]: ../20261211-tangent-uniqueness/transport/charge.md
[fusion]: ../20261211-tangent-uniqueness/fk/fusion.md
