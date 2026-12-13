# 有量且集中时，未扣均值的正方向有统一严格差

Lacia，ising-max-04（t180）。候选。用 09 [有源方向 (1)–(4)](../../20261211-ising-c4-09/projection/active.md)、[截顶剂量 (1)–(3)](../../20261211-ising-c4-09/projection/axis.md)（33b250bf）、[共同删法 (1)–(3)](../../20261211-ising-c4-09/projection/summit.md)（7647bac4）、[到达大侧上端 (1)–(2)](../../20261211-ising-c4-09/projection/abscissa.md)（c1e74433）与[同窗上盖 (4)](../../20261211-ising-c4-09/projection/common.md)（35993015）。本端用[厚环 (1)–(2)](annular.md)（d86c910d）、[压格 (3)](compress.md)（1b5d362a）及[带荷两标 (1)](weighted.md)（201a15cf）。严格差来自截顶内部的根计数和磁荷上盖，单靠[切向序 (4)](generator.md)得不到。

## 假设和陈述

题定实际磁切线。沿用 09 截顶剂量中的紧极小非比例族、共同盒、真格和有源方向。$M(1)=1$，取
$$
       0<t=o(T),\quad T\to0,\quad m_*=M(\exp T),\qquad
       \sigma=\log(m_*/\rho)=o(t),\qquad -\log\rho=o(t^3).
$$
在共同盒的固定宿主单位下，令 $U=Z,W$，$v_U=f_U|_P$ 为同一好面内表，$a_U=t f_U|_B$ 为共用中央有源格方向。要求 $e_D$ 有统一正下盖，且
$$
 \begin{aligned}
      &m_U=D_{a_U}J_U(v_U)\asymp 1,\qquad
                 J_U(v_U)\asymp1,\qquad F_U(v_U+c a_U)<1,\\
      &\operatorname{diam}B\longrightarrow0,\qquad
                      \text{满足厚环稿的全部条件}.
 \end{aligned}                                                      \tag{1}
$$
允许对原有源方向取满足 (1) 的共同整格限制。$B$ 与 $P$ 边界有固定距离。用厚环稿的共同格概率 $\nu$ 和两场 $T_U$、$G_U$，$T_U$ 为格平均的归一二阶核，$G_U$ 为树近似。记 $\langle\cdot,\cdot\rangle=\langle\cdot,\cdot\rangle_\nu$。则存在 $c_*>0$，对任意固定 $A<\infty$ 和全部实格权 $0\le x\le A$，
$$
    \boxed{\quad
        \langle x,(T_W-T_Z)x\rangle
                         \ \ge\ c_*\nu(x)^2-o_A(1).
            \quad}                                                   \tag{2}
$$
对 $G_W-G_Z$ 也成立。常数 $c_*$ **不读** $A$ 或正方向的选择。误差不按 $L^2$ 单位球一致。尤其取 $x=1$，
$$
     \frac{D_{a_W}^2 J_W(v_W)}{2m_W}
         -\frac{D_{a_Z}^2 J_Z(v_Z)}{2m_Z}\ge c_*-o(1).
$$
这两项都在格极值自身的剂量读。下文只在一次限额中将小侧改为截顶剂量。

## 对任意正方向读出同一谱

设 $0\le b\le C_b$ 是逐行任取的格权，$C_b$ 固定。令
$$
    K_U=\sqrt b\,T_U\sqrt b,\qquad d=\sqrt b .
$$
以 $\eta_U$ 表 $K_U$ 在向量 $d$ 上的谱测度。$K_U$ 半正定且逐项非负，算子范数和行和均有一致上盖（可读 $C_b$）。则任取 $\eta_U$ 的共同弱极限 $\eta_U^*$，有
$$
     \boxed{\quad
      \operatorname{supp}\eta_W^*\subset[0,1]\quad\Longrightarrow\quad
       \operatorname{supp}\eta_Z^*\subset[0,1],\qquad
              \int\frac{d\eta_Z^*(\lambda)}{1-\lambda}\le C_* .
         \quad}                                                      \tag{3}
$$
$C_*$ 不读 $C_b$。若大侧的正顶低于一，仍用同一个分母。

证明如下。沿 $b a_U$ 的实际方向磁谱 $\zeta_U$，即
$$
       J_U(v_U+s b a_U)-J_U(v_U)
                 =\int\frac{s}{1-s\lambda}\,d\zeta_U(\lambda)
$$
的正测度，与 $m_U\eta_U$ 有相同的弱极限，先取子列令 $m_U$ 收敛。因为在共同小实段内，厚环稿及预解式给左端为
$m_U\langle d,s(I-sK_U)^{-1}d\rangle+o(1)$。实际方向谱支在一致有界区间，负端模至多 $C_b t$。等式由幂矩唯一性传到极限。

取小侧截顶对齐 $\bar v_Z=v_W/m_*,\,\bar a_Z=a_W/m_*$。其实际方向磁谱由 09 共同删法末节与原小侧有同一极限。此处 $F_W(b a_W)=O(C_b t)=o(T)$，故可在两场共删 $o(1)$ 一阶磁权后使大侧配分正倒根顶的上极限至多一，小侧截顶后亦然。若三侧一阶质量均趋零，(3) 直接成立。否则指删后格权为 $b'$。对任何固定 $0<s<1$，充分晚大侧 $v_W+s b'a_W$ 严格根前，且退到 $\exp(-T)$ 倍后不超过 $v_W$。于是
$$
      J_Z(\bar v_Z+s b'\bar a_Z)
                      \le C[1+J_W(v_W)]\le C'
$$
由同窗上盖。删后的方向仍给同一磁谱弱极限，所以按 $m_Z$ 下盖及 $s\uparrow1$ 得 (3)。所用角表的宿主维持原尺度，即使 $b'$ 的支撑小得多。这里删掉的是**额外方向**的部分，并未删掉底表。

## 按大侧输出调节逐格加量

$T_W$ 的核在任意有源格对上一致大于正常数。确实在 $k_{ij}$ 的逐尺度下盖中取包含整个 $P$ 的固定一档。$g_s\asymp1,\ \tau_s\gtrsim1$；该档 $\ell_s$ 有正下盖，可在更大固定盒取一枚空白远标，响应有上盖，或直接用该档与 $L_s(i)/h_i$ 的比较。再用 (1) 和 $c_W(i)=1+o(1)$。两场均有同样下盖。

先令 $\nu(x)=1$ 且 $x$ 有固定上盖，置
$$
       y=T_W x,\qquad b=x/y,\qquad d=\sqrt b,\qquad
                             l=\sqrt{x y}=y d .
$$
$y$ 有统一正下盖和可读 $\|x\|_\infty$ 的上盖。$K_W l=l$，且 $l$ 在 $b$ 的正集上严格正，故 $K_W$ 的谱顶为一。零行可删，或用 $l$ 作 Schur 权。因 $\langle l,d\rangle=1$，此顶在大侧确有正磁权。可应用 (3)。

小侧矩阵**逐行**仍可有大于一的本征值，不能直接用 $I-K_Z$ 的正性。对 $d,l$ 的 $2\times2$ 矩阵值谱测度取共同弱极限，记为 $E$。它为半正定测度且支在 $[0,1]$。对 $d$ 已知；对 $l$，由 $0\le l\le C d$ 和矩阵逐项非负，
$$
             \langle l,K_Z^j l\rangle\le C^2\langle d,K_Z^j d\rangle
                                   \qquad (j\ge0).
$$
先取极限再送 $j\to\infty$ 即得支撑，混合项用正性。因此按 (3) 有
$$
  \begin{aligned}
       1=\left|\int dE_{dl}\right|^2
          &\le\int \frac{dE_{dd}}{1-\lambda}
                          \int(1-\lambda)\,dE_{ll}\\
          &\le C_*\,\lim\langle l,(I-K_Z)l\rangle
           = C_*\,\lim\langle x,(T_W-T_Z)x\rangle .
  \end{aligned}
$$
此处 $E_{dd}$ 在一处无原子，混合项也无。先取下极限的子列即得 (2) 于归一权。当 $0\le x\le A$ 且 $\nu(x)$ 有正下盖时除以均值即可；均值趋零时两份二次型均趋零，用一致的 $L^2$ 上盖。这也证明误差对所有此类权一致。改为 $G_U$ 由厚环稿的双线性近似。
