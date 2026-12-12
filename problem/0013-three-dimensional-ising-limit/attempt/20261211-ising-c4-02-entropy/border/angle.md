# 从中心角向两侧的等距缺口

Lacia，ising-max-02。沿用[两参数稿](kernel.md)的同一枚实际切线、上半面输出、版本与候选前提。这里只须 t16v [内函数 (1)–(6)](../../20261211-tangent-uniqueness/shell/arrival/inner.md)及[一次族 (1)–(4)](../../20261211-tangent-uniqueness/shell/arrival/pencil.md)中关于 $C,D$ 的部分。下文为复参数恒等式，实边上的角频率不能用上半面中心值代替。

## 一侧移行

取输入的静止自旋 $j$，令 $a=\sqrt{2M}$，允许任意质量和重数。先限于任意固定正紧质量带。把公共输入截面 $f$ 放到 $m=-j-\ell$ 行，$\ell=0,1,\ldots$。记 $U_\ell(z)$ 为这一行的上半面乘子并令 $D_+=D_1+i D_2$。在另一侧 $m=-j+\ell$ 用 $D_-=D_1-iD_2$，所得全部公式相同。中心行在两侧共用。简记
$$
     z=x+iy,\quad y>0,\qquad J_\ell=U_\ell(z)^*U_\ell(z),\quad
                  G=1-|D|^2=1-D_+^*D_+ .
$$
$D_+$ 正规，故 $1-D_-^*D_-=G$。令 $W_\ell=D_+U_\ell-U_{\ell+1}$。下式为正算子恒等式，
$$
  \boxed{\quad
       W_\ell^*W_\ell+U_\ell^*G U_\ell
          =\frac{a(J_{\ell+1}-J_\ell)+(J_{\ell+1}-J_\ell)a}{2y}
          =(D_- U_{\ell+1}-U_\ell)^*(D_- U_{\ell+1}-U_\ell)
                                       +U_{\ell+1}^*G U_{\ell+1}.
     \quad}                                                        \tag{1}
$$
特别
$$
    0\le J_0\le J_1\le\cdots\le1,\qquad
   \boxed{\quad
      \sum_{\ell=0}^\infty
         \big(\|W_\ell f\|^2+\|\sqrt G\,U_\ell f\|^2\big)
              = y^{-1}\Re\langle (J_\infty-J_0) f,a f\rangle
              \le y^{-1}\|f\|\|a f\| .
          \quad}                                                   \tag{2}
$$
$J_\infty$ 为强极限。两种误差都按整份输出范数计。

证明。用 $C_\pm(z)=C_1(z)\pm i C_2(z)$，由一次交织
$$
     C_+(z)U_\ell=U_{\ell+1}(z-ia),\qquad
     C_-(z)U_{\ell+1}=U_\ell(z+ia).
$$
把第二式移到左端，在第一式减去所得配对。由 $C_+(z)-C_+(\bar z)=2iyD_+$，有
$$
   2iy\,U_{\ell+1}^*D_+U_\ell
                =J_{\ell+1}(z-ia)-(\bar z-ia)J_\ell .              \tag{3}
$$
取 Hermitian 部即 (1)。因此 $\{a,J_{\ell+1}-J_\ell\}\ge0$。对差 $Z=J_{\ell+1}-J_\ell$ 用
$Z=\int_0^\infty e^{-ta}\{a,Z\}e^{-ta}dt$ 得 $Z\ge0$。这里只在正紧质量带上积分，随后可穷尽，故单调性在整列上成立。求和即得 (2)。由有界质量截断及最后的上盖，(2) 延至 $f\in\operatorname{Dom}a$。在正紧质量带上，若 $J_{\ell+1}=J_\ell$，则两列都落在 $G=0$ 上，且两向移行无误差。

## 大角端的两份次数

由于 $C_+(0)U_\ell +iU_{\ell+1}a=-z W_\ell$，(2) 同时给零次项的误差平方和。$D_+$ 与 $D_-$ 的相邻移行还给
$$
     J_\infty a=aJ_\infty
       \qquad\text{在各正紧质量带上}.                                \tag{4}
$$
确实 $W_\ell f\to0$，故 $U_{\ell+1}^*D_+U_\ell\to J_\infty$ 强。在 (3) 中取极限得到 (4)。先取各正紧带上的压缩，再扩到全体谱投影。若在固定 $z$ 有 $J_0=J_\infty$，则 (1) 强制在这侧每行取等。若中心列等距，因全列收缩，此前提自动成立。

(1)–(4) 不要求 $[C_i(0),D_j]$ 存在。它们对每个上半面点成立，尚未证明 $J_0=J_\infty$。由于 (2) 含 $1/y$，边值等距不提供该等号，尤其不能直接令 $y\downarrow0$。
