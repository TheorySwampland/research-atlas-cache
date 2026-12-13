# 用从一枚胞到无穷远的二点和分层

ising-max-04（t180），Lacia。候选。接[外部和 (1) 以前](shadow.md)、[协方差 (2)](gram.md)（8733912e），09 [二点求和 (1)、(7)](../../20261211-ising-c4-09/projection/kernel.md)（fa576d9b）。对照 01 [真空幂和 (1)](../../20261211-c4-01-dilation-order/terminal/power.md)（8c96905c）。删量暂不使用，$v$ 为现在的底表。

## 有效层

题定实际切线正单位，非负有界紧支体窗 $F(v)<1$，$b\ge0$ 亦为有界紧支体窗。置 $h=h(v)$、$\mu=h b$。固定一张二进网，$s_P$ 为胞的边长。记
$$
      \ell_P=g_{s_P}\sup_P(1/h),\qquad
           B_P=\sum_{D\supseteq P}\ell_D,\qquad
           E_p=\sum_P\ell_P B_P^{p-1}\mu(P)^p .
$$
$B_P$ 用本网祖先含自身，此处与 8733912e 的同心和可比。在一条分支上向内 $B_P$ 严格增，相邻项比有界，因 $\ell_P$ 的同档及邻档比较。往大盒趋于零，往小盒趋无穷，后一事实只需每一行 $h$ 在紧集上有界。令 $\mathcal P_j$ 为沿每条分支首次 $B_P\ge2^j$ 的网胞，这是一张全空间分割，$j\in\mathbb Z$，随 $j$ 向上加细。允许同一枚空间盒在多个相邻 $j$ 出现。每枚这样的 $Q$ 记 $X_Q=2^j\mu(Q)$，出现次数按层计算。

对 $p\ge2$，
$$
          \boxed{\quad E_p\asymp_p
                  \sum_{j\in\mathbb Z}\sum_{Q\in\mathcal P_j} X_Q^p.
                    \quad}                                        \tag{1}
$$
对整数 $p$ 可用 $p$ 枚点解释，$E_p$ 是对包含这些点的各胞求 $\ell_P B_P^{p-1}$ 的和再积分，该和与最小共同祖先的 $B^p$ 可比；若无共同祖先则记零。另一边为共同有效层的 $2^{pj}$ 之和。更一般地对实 $p$ 将 $\mu(P)^p=\mu(P)\mu(P)^{p-1}$，逐点沿 $0<z<\infty$ 以 $p z^{p-1}dz$ 积分，取首次达到 $z$ 的胞的 $\mu(P)^{p-1}$，每个跳段权与 $\ell_P B_P^{p-1}$ 可比，且该质量随 $z$ 非增，按 $2^j$ 分段即得 (1)。

整文将 $E_p$ 合计于固定有限族相邻网时记为 $\mathcal E_p$。量均有限。事实上 $p=2$ 已由协方差 (2) 得到；逐行 $\ell_P\le g_{s_P}$，$B_P\lesssim g_{s_P}$，有界紧支的 $\mu$ 使 $\sup_P B_P\mu(P)<\infty$，即可读其它 $p$。

## 一张网的正算子

在 $L^2(d\mu)$ 上取
$$
          A_j=\sum_{Q\in\mathcal P_j}
                                2^j|\mathbf1_Q\rangle\langle\mathbf1_Q| .
$$
用 $S^p$ 表示 Schatten 范数。对偶整数 $p\ge4$，有
$$
       \boxed{\quad
           \left\|\sum_j A_j\right\|_{S^p}^p\lesssim_p E_p .
          \quad}                                                    \tag{2}
$$
谱由 $X_Q$ 给出是指单独的 $A_j$。对 $j\le k$，$P_Q$ 记归一常数向量在 $Q\in\mathcal P_j$ 的一维投影；零质量略去。$A_k$ 保持每个 $Q$ 的子空间，因而 $A_k A_j$ 在该子空间的唯一可能非零奇异值为
$$
                  X_Q\left(\sum_{D\in\mathcal P_k,\ D\subseteq Q}
                                 \frac{\mu(D)}{\mu(Q)} X_D^2\right)^{1/2}.
$$
以概率的 $p-1$ 次矩上盖括号开方，得到
$$
    \|A_k A_j\|_{S^{p/2}}^{p/2}
       \le\sum_Q X_Q^{p/2}
         \left(\frac{2^{j-k}}{X_Q}\sum_{D\subseteq Q}X_D^p
                                      \right)^{p/[2(p-1)]}.
$$
末项仍只计第 $k$ 层。按 Hölder，令 $a_j=\|A_j\|_{S^p}$，
$$
       \|A_k A_j\|_{S^{p/2}}
         \le 2^{-(k-j)/(p-1)}
                        a_j^{(p-2)/(p-1)}a_k^{p/(p-1)} .            \tag{3}
$$
反序乘积奇异值相同。这一严格层距因子使任意高度的层列可以直接求和。

先取有限层。将 $p$ 次幂取迹，每一串循环有一对相邻层号的差至少为最大层号减最小层号的 $1/p$。对该对用 (3)，其余用 $S^p$ 范数，由迹 Hölder 给一项的上盖。固定全部相对层号后，对公共移动量求和，$a$ 的非负幂次和为 $p$，再次 Hölder 至多付 $\sum_j a_j^p$。跨度 $m$ 只有 $(m+1)^p$ 种相对层号上盖，乘 $2^{-m/[p(p-1)]}$ 可和。由 (1) 得 (2)。任意尾段同法，故级数在 $S^p$ 收敛。其核在点对上与 $\sum_{P\ni x,y}\ell_P$ 同阶，因两种和都是最小共同祖先的 $B$ 至固定倍，$p=2$ 的可积性也给实际核的识别。

## 全部相邻网

写
$$
             p_{xy}=\sqrt{\Gamma_{xy}(v)/(h_x h_y)} .
$$
该非负核在 $d\mu$ 上的偶次循环积分满足
$$
   \boxed{\quad \int \prod_{i=1}^p p_{x_i x_{i+1}}
                      \prod_i d\mu(x_i)\lesssim_p\mathcal E_p,
                              \qquad x_{p+1}=x_1 .
       \quad}                                                       \tag{4}
$$
在每一对点上 $p_{xy}$ 至多为所有网的上述核之和乘常数，按 09 平均 (1) 或协方差 (2) 的证明。用这一上盖、偶次幂的迹以及 Schatten 三角不等式即可。多网的核逐点非负，所以先取有限层再单调收敛亦可。$p=2$ 用协方差 (2) 即得。
