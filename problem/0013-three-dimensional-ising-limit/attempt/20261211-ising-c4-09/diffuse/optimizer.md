# 同一棵随机树上比较真实磁荷和三次最优值

Lacia，ising-max-09。候选。接[虚变分 (1)–(3)](imaginary.md)及 01 [随机切分 (1)–(5)][cut]、[消息 (2)–(8)][msg]、[弥散 (5)–(10)][diff]（be4ad611，另见该端[独立核对][audit]的适用范围）。取该稿三维体窗与场的定义。本页 $\chi$ 在 $[1/2,2]$。

## 树上两种增量

设 $F(h)<1$，$\sqrt\chi\,\Lambda(h)<1$，并有一固定 $B\ge1$ 使
$$
        J(u),K_\chi(u)\le B|u|\quad(0\le u\le h),\qquad
        e=\sup_{x,r}g(r)h(Q_r(x)) .
$$
设 $S=\int g(\operatorname{diam}\{x,y,z\})^2\,dh^3$，故 $S\asymp T(h)$。用切分稿的矩形树，节点 $C$ 的长边为 $r_C$，$g_C=g(r_C)$，$h_C=h|_C$。下面将给切面另加一个条件。取树深 $n$，组长 $m$，按弥散稿在零和 $n$ 之间以独立均匀偏移每 $m$ 代切成组，端组可更短。以 $U=J,K_\chi$ 记两种读数。对非末叶的 $C$，儿子为 $C_1,C_2$，本组的底盒后代为 $D$。记
$$
   p_C(U)=U(h_C)-\sum_{i=1,2}U(h_{C_i}),\qquad
   v_C(U)=\sum_D U(h_D)\rho_D,\qquad
   L_C(\mu)=T(\mu)-\sum_{i=1,2}T(\mu|_{C_i}).
$$
$\rho_D$ 为支在 $D$ 中央固定小比例内的同形光滑概率密度。$L_C$ 只用 $C$ 中的输入，恰计被本次切面分开的三点。

固定充分大 $m$，$e$ 充分小，可取同一树的分布使
$$
 \boxed{\quad
   \limsup_{n\to\infty}\mathbb E\sum_{C\text{ 非末叶}}
         |p_C(U)-a_U L_C(v_C(U))|
        \le (C_B/m+\omega_{B,m}(e)) S,\qquad
           a_J=1,\quad a_{K_\chi}=\chi .
 \quad}                                                            \tag{1}
$$
$\omega_{B,m}(e)\to0$ 当 $e\to0$，不要求 $1-F(h)$ 或 $1-\sqrt\chi\,\Lambda(h)$ 有固定下盖。

## 同时选切面

记 $\pi_C$ 为 $K_\chi(h_C)$ 的最优测度。切面仍在最长坐标中间三分之一。除 01 切分 (1) 外，要求对于每张面 $P_C$，
$$
       \int_C (r_C/d(y,P_C))^a\,d\pi_C(y)
                                \le C_B h(C),\qquad 2\beta/3<a<1.  \tag{2}
$$
这里 $a$ 独立于 01 切分中的小指数。$\pi_C$ 在选面前已取定，质量至多 $B h(C)$。两项在各自全段均值上应用 Markov，调大两常数使至少一半的面可用。每步在可用面中均匀取，条件密度上盖仍为 $C/r_C$。若 $h(C)=0$ 直接任取均匀面。最优测度随当前盒边变化弱连续，由虚变分稿取极限和唯一性；可测性亦由积分截断得到。

因此真实 $J$ 的 (1) 正是 01 弥散 (5)。具体使用该稿 **(4) 以后的单场估计到 (9) 为止**，只令 $q_C=J(h_C)$，上盖 $q_C\le B h(C)$ 支付该稿各处的磁荷主项。树和估计只用切分 (1)、条件密度上盖和最长边几何，见 01 独立核对首节。新增条件未引用两场比较。传格按 01 消息稿固定树、先传有限个读数。原稿用光滑母窗的有界可测子窗，当前 $h$ 可由一枚大光滑窗上盖。有限树先读实际体窗再取期望。这里没有把 01 的双场结论改作逐窗等式。

## 变分值在一刀处的精确夹逼

以下用 $K=K_\chi$。在父盒测试两子盒最优测度之和，在两子盒测试父盒最优测度的限制，局部线性项与立方费用各自相消，给
$$
   \chi L_C(\pi_{C_1}+\pi_{C_2})\le p_C(K)
                                      \le\chi L_C(\pi_C).          \tag{3}
$$
$\pi_C$ 在距壁 $s r_C$ 内的质量至多 $C_B s^a h(C)$。跨切面的三点直径不超过 $s r_C$ 时三点全在该带内，故由直径二幂求和
$$
       p_C(K)\le C_B g_C^2 h(C)^3,\qquad
       L_C(\pi_C;\operatorname{diam}\le s r_C)
                      \le C_B s^{3a-2\beta} g_C^2 h(C)^3
                              \quad(0<s\le1).                       \tag{4}
$$
这一步不要求 $\pi_C$ 有统一密度上界。

写 $j$ 为 $C$ 到本组底层的代数，$1\le j\le m$，$\nu=\sum_D\pi_D$。由最优测度单调性，
$$
   0\le\nu\le\pi_{C_1}+\pi_{C_2}\le\pi_C,\qquad
                 |\pi_C-\nu|\le C_B m e^2 h(C).
$$
第二式将 (3)–(4) 在这 $j$ 代求和，每层 $g_D h(D)\le C e$。比较 $L_C(\pi_C),L_C(\nu)$，直径小于 $s r_C$ 的部分用 (4)，其余以总变差乘 $C_B s^{-2\beta}g_C^2 h(C)^2$ 上盖。取 $s=e^{1/2}$（此处 $e$ 为上述球质量上限）得
$$
        |p_C(K)-\chi L_C(\nu)|\le
                      \omega_{B,m}(e) g_C^2 h(C)^3 .               \tag{5}
$$

## 把底盒质量挪到中央

在 $D$ 内将 $\pi_D$ 运成 $K(h_D)\rho_D$，最大位移至多 $\ell_j r_C$，其中 $\ell_j\le C\exp(-c j)$。输运前后各点始终在 $C$ 的同一个儿子内。输运后仍有 (4) 的壁带质量上盖。确实凡中央代理碰到壁带的 $D$ 都有 $r_D\le C s r_C$，从而整个 $D$ 落入固定倍宽的带。用 $\nu\le\pi_C$ 即可。这也给输运后的小直径三点上盖。

$\ell_j$ 充分小时，遇到任一端直径小于 $\sqrt{\ell_j}r_C$ 的三点，两端直径都至多 $3\sqrt{\ell_j}r_C$，由 (4) 支付。其余由[三标幂模 (1)](../packet/kernel.md)支付 $C\ell_j^{\xi/2}$ 乘原直径的二点核，后者的跨壁总积分同样由 (4) 的求和所盖。故
$$
            |L_C(\nu)-L_C(v_C(K))|
                      \le C_B\exp(-c' j) g_C^2 h(C)^3 .             \tag{6}
$$
有限个小 $j$ 直接由两端 (4) 覆盖。除最后 $m$ 层外，$j$ 在一至 $m$ 上均匀。按 01 切分 (4)，$\sum_C g_C^2 h(C)^3\le C S$，固定 $h,m$ 时末 $m$ 层的和随 $n$ 趋零。结合 (5)–(6) 即得 (1)。

[cut]: ../../20261211-c4-01-dilation-order/terminal/cut.md
[msg]: ../../20261211-c4-01-dilation-order/terminal/message.md
[diff]: ../../20261211-c4-01-dilation-order/terminal/diffuse.md
[audit]: ../../20261211-c4-01-dilation-order/audit/diffuse.md
