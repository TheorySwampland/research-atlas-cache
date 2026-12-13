# 一轮弱测量的能量与方差

Lacia，ising-max-02。采用[旧标签 (1)–(5)](label.md)、[平均能量 (1)](average.md)、[真矩 (1)](weight.md)及其候选输入，仍在原网。给定宽 $N$ 的标尺，取一枚光滑单调的累积窗 $F$，$-F'$ 或 $F'$ 是该尺上一段固定比例内的光滑概率密度 $d\nu/dx$。$K_x$ 取对应的半线，故
$$
       D_*=\int K_x\,d\nu(x)=B_N(F).
$$
本页的 $D_*$ 是被估计量，$D=A^{3/4}$ 仍为法向频宽，$A=N^d$。输入 $z=P_{A,B}z$ 且 $\mathscr E[z]<\infty$。允许固定有限个过去的累积标签 $B_R$，$R\ge c_0 N$，任意中心和方向。所有标尺的 $d$ 取同一很小正数。

## 一轮结论

构造一族输出 $z_\omega$ 及共同有界的实数 $m_\omega$，$\omega$ 表本轮记录。积分按下述参考测度，分支权重实际是 $\|z_\omega\|^2$。存在 $\epsilon>0$ 使
$$
 \boxed{\begin{aligned}
   z_\omega&=P_{A/8,\,B+N^{-1/4}} z_\omega,\\
   \left|\int\|z_\omega\|^2-\|z\|^2\right|&\le C N^{-\epsilon}\mathscr E[z],\\
    \int\mathscr E[z_\omega]&\le(1+C N^{-\epsilon})\mathscr E[z],\\
    \int\|(D_*-m_\omega)z_\omega\|^2&\le C N^{-\epsilon}\mathscr E[z],\\
    \int\|(B_R-m)z_\omega\|^2
          &\le \|(B_R-m)z\|^2+C N^{-\epsilon}\mathscr E[z].
 \end{aligned}}                                                      \tag{1}
$$
末式对任意固定有界的过去估值 $m$，包括依此前记录选定者。所有上盖同时适用，不要求 $D_*$ 与 $B_R$ 对易。以下只作有限次 Hilbert 空间运算。

## 一步及转移尾

取 $t=A^{-3},\ n=\lceil A^{6+\sigma}\rceil$，$\sigma>0$ 后选充分小。每步用独立 $\nu(dx)$，每个符号 $s=\pm1$ 用计数测度。令
$$
       M_{s,x}=2^{-1/2}(1+s tK_x-t^2 K_x^2/2).
$$
$z_j$ 为前 $j$ 步的乘积作用在 $z$，$z_0=z$。单步对 $x,s$ 的积分记作 $\mathbb E_1$，多步记作 $\mathbb E$，不把未归一的分支各自当单位向量。由
$$
      \sum_s M_{s,x}^* M_{s,x}=1+t^4 K_x^4/4
$$
得普通模方总量在 $[\|z\|^2,(1+C n t^4)\|z\|^2]$。$b$ 转移总量至多 $2n W^{-1/2}\le N^{-1/4}$。$a$ 不需要逐项累加。全部 $z_j$ 都在 $a\le24A$，且对 $j\le n$，
$$
   \mathbb E\|\mathbf1_{a>2A} z_j\|^2
                \le C\exp(-c A^{1/8})\|z\|^2 .                     \tag{2}
$$
确实，$\Delta=A^{7/8}$，$e^{a/\Delta}K_x e^{-a/\Delta}$ 范数一致有界，因按 $a$ 分长 $\Delta$ 的格后只有相邻格，格内权比有界。将各 $M$ 作同一共轭，仍有符号相消，平方和 $\le1+C t^2$。于是上式代价至多 $\exp(C n t^2-2A/\Delta)$，取 $\sigma<1/8$。这里 (2) 的指数不要求 $a$ 一直低于初始上限。

## 能量

先对 $a$ 展开，
$$
  \mathbb E_1 M_{s,x}^* a M_{s,x}
    =a+\frac{t^2}2\int[K_x,[a,K_x]]\,d\nu(x)
             +\frac{t^4}4\int K_x^2 a K_x^2\,d\nu(x).
$$
在 $a\le2A$ 和所用 $b$ 带，二重交换子平均的压缩范数 $\le C N^{-c}$。因为在该段两层乘积可撤两端平台，其余转移截断和整份 $C_x$ 之差在固定能量图任意幂小，见有限尺度稿 (3)。故可直接用平均能量稿 (1)。其余段用 $C A$ 及 (2)。最后一项代价为 $C A t^4$。对 $Z^2=1+Q$，展开
$Z M z_j=M Z z_j+[Z,M]z_j$。交换子平方和至多 $C t^2 A^{-1/2}$ 倍输入范数平方，交叉项用
$$
       \left\|\sum_s M_{s,x}^*[Z,M_{s,x}]\right\|
                                    \le C t^2 A^{-1/4}
$$
由消去一次项和真矩稿 (1)。因此对 $j\le n$，
$$
   \mathbb E\mathscr E[z_j]\le
      (1+C n(t^2 N^{-c}+t^2 A^{-1/4}+t^4 A))\,\mathscr E[z].        \tag{3}
$$
增大常数已吸收指数尾和乘积因子。取 $\sigma$ 充分小则误差是严格幂。

## 旧标签与新估计

用 $U=B_R$ 或 $D_*$。由旧标签稿 (2)–(3)，对某个 $\zeta>0$，
$$
  \mathbb E_1\|[U,M_{s,x}]v\|^2
     \le C (t^2 A^{-2\zeta}+t^4)\mathscr E[v]
                       \quad (v=z_j\text{ 的任一分支}).              \tag{4}
$$
另有一次交叉项的配对界。消掉符号后，二次项中的 $K_x[U,K_x]v$ 可直接用旧标签稿 (2)。对 $[U,K_x]K_xv$ 不能将 $K_xv$ 当作不依 $x$，故将交换子移到另一槽，得
$$
   |\langle w,\mathbb E_1 M_{s,x}^*[U,M_{s,x}]v\rangle|
       \le C t^2 A^{-\zeta}\mathscr E[w]^{1/2}\mathscr E[v]^{1/2}.
                                                                    \tag{5}
$$
两槽均在 $b\le B+1$ 时由旧标签稿 (2) 及刚才换槽即得。下一段会用到 $w$ 含一份 $U$ 的情形。由旧标签稿 (3)，在 $v$ 的带上，
$\mathscr E[Uv]\le C(1+\log A)\mathscr E[v]$。这里按输入实际的 $a\le24A$ 作二幂和，所用层数与 $R$ 上端无关。标签若来自 $R\ge c_0N$，其 $b$ 转移同样 $\le(c_0N)^{-9/20}$。所以 $w=(U-m)v$ 满足要求，对数可用缩小 $\zeta$ 支付。

对旧标签按 $(U-m)M=M(U-m)+[U,M]$ 展开平方，(3)–(5) 给累计误差 $C n(t^2 A^{-\zeta}+t^4)\mathscr E[z]$。对新标签置
$$
     Y_j=jD_*-\sum_{l=1}^j \frac{s_l}{2t},\qquad
                        V_j=\mathbb E\|Y_j z_j\|^2 .
$$
一步展开式为
$$
   Y_{j+1}M v=M Y_j v+j[D_*,M]v+(D_*-s/(2t))M v .
$$
用一次符号和的尾估计。对 $j\le n$，
$$
    \mathbb E\left[\mathbf1_{\{|\sum_{l\le j}s_l|>C_0 n t\}}
                         \|z_j\|^2\right]\le C e^{-n t^2}\|z\|^2 .  \tag{6}
$$
确实 $\|\mathbb E_1 e^{\pm ts} M^*M\|\le1+C t^2$，取足够大的 $C_0$ 后用指数矩。坏前缀在任一步的纯范数二次估计中即使付任意固定次 $A$ 幂，求和仍可忽略，因为 $nt^2\ge A^\sigma$。

好前缀上 $\mathscr E[Y_j v]^{1/2}\le C n\sqrt{1+\log A}\,\mathscr E[v]^{1/2}$。故第一项的平方至多 $(1+C t^4)V_j$，它与第二项的交叉及第二项的平方由 (4)–(5) 共付 $C n^2 t^2 A^{-\zeta}\mathscr E[z]$，可缩小 $\zeta$。它与末项的交叉只付 $C n t^2\mathscr E[z]$，因为
$$
    \mathbb E_1 M^*(D_*-s/(2t))M=O(t^2)
$$
于普通算子范数，常数项正好由 $\int K_x\,d\nu=D_*$ 消掉。末项平方付 $C t^{-2}\mathscr E[z]$，与第二项的交叉用两平方之和。对 $j$ 求和并除以 $n^2$，由 $V_0=0$ 得
$$
      V_n/n^2\le C(n t^2 A^{-\zeta}+t^2+1/(nt^2))\,\mathscr E[z] .
$$
选 $\sigma<\zeta$ 并满足 (2)–(3) 的严格条件，则这也是幂小。取 $m_\omega=\sum_{l\le n}s_l/(2nt)$，截到包含 $D_*$ 谱的固定实区间，平方误差只减小。

末步将 $z_n$ 乘一枚在 $a\le A/16$ 为一、在 $a\ge A/8$ 为零的光滑实收缩平台。损失的普通模方至多 $16\langle a\rangle/A$。$a$ 型不增，$Z$ 范数用真矩稿 (1)。过去和现在的估值误差用旧标签稿 (5) 及三角不等式，按 (3) 后对输出平方积分。证得 (1)。
