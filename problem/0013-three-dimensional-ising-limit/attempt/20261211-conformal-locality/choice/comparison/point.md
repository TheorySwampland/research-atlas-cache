# 逐构形的表面键总响应

固定最近邻临界零场自由态，记 $H=\{x_3\ge0\}$，$P=\mathbb Z^2$，$\varepsilon_i=\sigma_{(i,0)}\sigma_{(i+e_1,0)}$。给定 $n\ge2$ 枚格站 $x_j=(z_j,t_j)$，$n$ 偶。记 $t_*=\min_j t_j$，$y_j(h)=(z_j,t_j-t_*+h)$。定义正响应
$$
   U_n(\mathbf x)=\sum_{h\ge0}\sum_{i\in P}
     \operatorname{Cov}_H\left(\varepsilon_i,\prod_{j=1}^n\sigma_{y_j(h)}\right).
$$
它用同一枚 $\varepsilon_0$ 和所有允许的整组平移即可计算。各项由 GKS 非负。$U_n$ 在同时平移 $\mathbf x$ 时不变。各点不必共面，允许多枚点同时达到最低高度。

取 $g_R=\sqrt{G(0,\lfloor R\rfloor e_1)}$，$G$ 是全格二点。用[整层标定 (7)](../front.md)、[贴壁臂](../../surface/arm.md)、[表面偶上盖](../../surface/third.md)及[滑动幂界](../../field/base.md)中的原格输入，不假设尺度律。给定 $c_0>0$，$C_0<\infty$，各点两两最大范数距离介于 $c_0R$ 和 $C_0R$。则有
$$
 \boxed{\quad
   c_\partial U_n(\mathbf x)
        = E_{\mathbb Z^3}\prod_{j=1}^n\sigma_{x_j}
                    + O_{n,c_0,C_0}(g_R^n R^{-\xi}) .\quad}           \tag{1}
$$
$\xi>0$ 与 $n$ 无关。标准 GKS 配对下盖与 Wick 上盖使主项两侧可比于 $g_R^n$。这将[平面磁窗的总响应](../wall.md)换成了逐点的相对估计。

## 各高度的开销

令 $a=1+h$，$a_j=1+h+t_j-t_*$，$s_j=\min(a_j,R)$，$\gamma<3/4$ 满足 $g_s/g_R\lesssim(R/s)^\gamma$，$1\le s\le R$。写
$$
 u_j=g_{s_j}(s_j/R)^{1+\kappa},\qquad
 B_h=\prod_j(R/s_j),\qquad
 b_i=1+\min_j |(i,0)-y_j(h)|_\infty .
$$
这里 $\kappa>0$ 用贴壁臂中的值。先证
$$
 \begin{aligned}
    \left| E_H\prod_j\sigma_{y_j(h)}\right|&\le C\prod_j u_j,\\
    \left|\operatorname{Cov}_H\left(\varepsilon_i,
                          \prod_j\sigma_{y_j(h)}\right)\right|
                        &\le C b_i^{-3}\prod_j u_j .
 \end{aligned}                                                       \tag{2}
$$
所有固定倍数可依赖 $n,c_0,C_0$。

取 $r=cR$，$c>0$ 足够小。单点先在半宽 $c' s_j$ 的完整小盒内投影，界为 $C g_{s_j}$，小半径可直接保留原自旋。若 $a_j\ll r$，再从与该点对应的贴壁半盒传到半宽 $r$，由奇性和接线臂上盖多获 $C(s_j/r)^{1+\kappa}$。这一步的贴壁内盒与 $a_j$ 同量级，外盒以 $(z_j,0)$ 为中心。若 $a_j$ 不小于 $r$ 的固定小倍，前一步完整小盒已经足够。所有这些盒可限于各点周围 $c_0 R/10$ 内，故可先给定盒外记录，再将各点的上盖相乘。得第一式。这里及下文使用的投影是条件到分开各区的格面，最近邻性保证域内分解。

在第二式先中心化底键。若 $b_i$ 至少为 $R$ 的固定小倍，可缩小上述各点的盒子并另在底键附近取半宽 $c'' b_i$ 的贴壁半盒。中心化底键到该盒外的条件均值由表面偶上盖至多 $C b_i^{-3}$。这给第二式。

若 $b_i$ 远小于 $R$，最近的点 $y_l$ 唯一。先在 $b_i$ 的小固定倍上分别投影底键和 $y_l$，前者花 $C b_i^{-3}$，后者按第一式的单点论证花 $C g_{s_l}(s_l/b_i)^{1+\kappa}$，因为 $s_l=a_l\le b_i$。将两者合为一个翻号奇函数，支在半宽 $O(b_i)$ 的贴壁半盒内，再传到半宽 $r$ 的贴壁半盒，多付 $C(b_i/R)^{1+\kappa}$。其余各点仍可分开处理。$b_i$ 有界且底键与磁点重合时，直接把中心化底键与该点合成有界奇函数即可。故 (2) 成立。

因 $\sum_i b_i^{-p}\le C_{p,n}a^{2-p}$ 对 $p>2$ 成立，令 $\nu=1+\kappa-\gamma>0$，得到
$$
   \sum_i\operatorname{Cov}_H\left(\varepsilon_i,
                          \prod_j\sigma_{y_j(h)}\right)
                     \le C a^{-1}g_R^n B_h^{-\nu}.                  \tag{3}
$$
这项单独不用于无穷高处求和。

## 在高处使用整层标定

取 $h$ 足够大。在每个点周围选半宽 $c s_j$ 的小盒，$c$ 足够小，给定各盒面后用各自的条件均值之积作 $A$。格面支撑 $V$ 是这些小盒面的并。小盒全在底面以上，内部律不因删除底面站而改变。故整层期望差及逐键协方差与原来的自旋乘积相同，且
$$
      E_*\le\|A\|_\infty\le C\prod_jg_{s_j}\le C g_R^n B_h^\gamma .
$$
底面站 $i$ 到 $V$ 的距离下盖于 $c' b_i$。即使小盒相隔很远，按每枚盒单独计算这个距离和即可。用[整层标定 (7)](../front.md)，$0<\eta\le1$ 可缩小，
$$
 \begin{aligned}
   E_H\prod_j\sigma_{y_j(h)}-E_H\prod_j\sigma_{y_j(h-1)}
    &=c_\partial\sum_i
      \operatorname{Cov}_H\left(\varepsilon_i,\prod_j\sigma_{y_j(h)}\right)
           +O\left(g_R^n B_h^\gamma a^{-1-\eta}\right).
 \end{aligned}                                                       \tag{4}
$$
在 $a\ge R$ 时 $B_h=1$，右边余误可和。左边的期望差由增域单调非负，且无穷高处趋向全格期望，故原正级数收敛。

## 把层次在乘积门槛处分开

取小的 $\theta>0$，$H_0$ 为 $B_h\le R^\theta$ 的首个高度。因至少一枚点最低，$1+H_0\ge R^{1-\theta}$，且 $H_0\le\lceil R\rceil$。对 $h<H_0$ 用 (3) 求和得至多 $C g_R^n R^{-\theta\nu}\log(2R)$。按 (2)，$H_0-1$ 高度的期望亦至多 $C g_R^n R^{-\theta\nu}$。对 $h\ge H_0$，(4) 所有余误之和至多
$$
          C g_R^n R^{\theta\gamma-(1-\theta)\eta}.
$$
只需 $0<\theta<\eta/(\gamma+\eta)$，余误均有固定正幂，再取任意 $0<\xi<\min(\theta\nu,(1-\theta)\eta-\theta\gamma)$ 即得 (1)。比较中的幂数与点数无关，常数仍可依赖点数。
