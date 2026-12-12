# 非负磁源的三次容量

沿用[分离合并](merge.md)的模型及输入。$L(h)=\ell(e^{\sum_i h_i\sigma_i})/E e^{\sum_i h_i\sigma_i}$ 表示有限非负源的远端磁荷，允许正无穷强度。取 $v_i=\tanh h_i$，$q_r=G(re_1)$，$r\ge1$。对支在同一有限集的非负权 $w$ 定义
$$
 \begin{aligned}
   |w|&=\sum_i w_i,\qquad
   \mathcal E(w)=\sum_{i,j,l} w_iw_jw_l\, q_{1\vee\operatorname{diam}\{i,j,l\}},\\
   \mathcal C(v)&=\max\{|w|:0\le w\le v,\ \mathcal E(w)\le |w|\}.
 \end{aligned}
$$
直径按最大范数，求和允许相同的点。下面的估计对点数、几何、场强一致。
$$
           \boxed{\qquad c\,\mathcal C(v)\le L(h)
                                  \le C\,\mathcal C(v).\qquad}      \tag{1}
$$
把能量约束中的常数一换为任意固定正数只变比较常数，将权整体缩小即可。对于同号硬钉，$v$ 就是钉集指标。

## 小源的下界

先证对任意非负有限权 $w$，
$$
                   L(w)\ge\frac{|w|^2}{|w|+C\mathcal E(w)}.          \tag{2}
$$
零权时取零。这里 $L$ 的参数是实际磁场。先在有限连通自由图上固定一枚远站 $y$，写 $f(z)=E_{z w}\sigma_y$，$a=f'(0)>0$。由[多变量 Lee–Yang 性](../field/first-zero.md)，$f$ 在右半平面解析且实部为正。确实，在 $y$ 加独立变量场 $s$，固定其余正实部场时的配分为 $A e^s+B e^{-s}$，故 $|B|\le|A|$，在 $\Re s>0$ 有正实部磁化。其余场中允许零，先添加共同小正数再用 Hurwitz，分母在 $\Re z>0$ 不会恒零，且正实轴上磁化严格正。

写 $b=-f'''(0)/6$。有
$$
                       f(t)\ge \frac{at}{1+(b/a)t^2}
                                    \qquad(t>0).                   \tag{3}
$$
给出复变量一步的证明。若 $J$ 映右半平面到自身，则
$$
       \frac{\Re J(z)\Re J(s)}{|J(z)+\overline{J(s)}|^2}
                     \ge\frac{\Re z\,\Re s}{|z+\bar s|^2} .
$$
这是分别以 $s,J(s)$ 为基点的圆盘变换后使用 Schwarz 引理。对 $J=1/f$ 和实 $s\downarrow0$，用 $f(s)=as-bs^3+O(s^5)$，得到 $\Re J(z)\ge a^{-1}\Re(1/z)$。于是 $R(z)=J(z)-1/(az)$ 实部非负。它或者恒零，或者在右半平面实部严格正。后一种情形再用同一圆盘收缩于 $0<s<t$ 给 $R(t)/t\le R(s)/s$，令 $s\downarrow0$ 得 $R(t)\le t b/a^2$，证 (3)。

现在先固定 $y$ 送自由耗尽，再送 $|y|\to\infty$。线性项 $a/G(0,y)\to |w|$。三次项为四点累积量的加权和。设 $i,j$ 是 $i,j,l$ 中最近的一对，$d=1\vee\operatorname{diam}\{i,j,l\}$，则 GKS 给
$$
       -U_4(i,j,l,y)\le G(i,l)G(j,y)+G(j,l)G(i,y).
$$
两条含 $l$ 的近端二点都至多 $C q_d$，包括重复点。故 $\limsup b/G(0,y)\le C\mathcal E(w)$。取 (3) 的 $t=1$ 得 (2)。因 $0\le w\le v\le h$，由单调性即得 (1) 左式。

## 由合并损失分配质量

取充分大的固定整数 $D$。把全部支撑放进一枚边长 $D^n$ 的格方，递归均分为 $D^3$ 个子方，直至单站。对每一方 $Q$ 写
$$
             L_Q=L(h\mathbf1_Q),\qquad S_Q=\sum_{P\prec Q}L_P,
$$
$\prec$ 表示直接子方。非叶有 $L_Q\le S_Q$，由[次模性](merge.md)。顶方得到质量 $M_Q=L_Q$，逐层令
$$
            M_P=M_Q\, L_P/S_Q,\qquad \theta_Q=M_Q/L_Q .
$$
只在正质量处分配，零质量分支直接置零。于是 $0\le\theta_Q\le1$，在所有正质量子方上有同一个比 $\theta_P=\theta_Q L_Q/S_Q$。叶片定义 $w_i=M_{\{i\}}$。它满足
$$
                  0\le w_i\le v_i,\qquad |w|=L(h),\qquad
                         \sum_{i\in Q}w_i=M_Q .
$$

设 $Q$ 边长 $r=D^j>1$，称 $L_P\ge S_Q/(2D^3)$ 的子方为大子方。它们的总 $M$ 至少 $M_Q/2$。取固定大整数 $K$ 足以应用[分离合并 (2)](merge.md)。分两种情形。

* 若有两个大子方中心距至少 $K r/D$，对它们应用合并下界。各子方可用格点为中心、半径 $r/D$ 的盒包住，取 $K$ 时吸收取整。其余各方再加进去由次可加性，得到
  $$
       S_Q-L_Q\ge c_D q_r S_Q^3 .
  $$
  因而
  $$
       q_r M_Q^3
            \le C_D M_Q \theta_Q^2(1-L_Q/S_Q)
            \le C_D\big(M_Q\theta_Q^2-\sum_{P\prec Q}M_P\theta_P^2\big).
                                                                    \tag{4}
  $$
* 否则，全部大子方落在固定至多 $C_K$ 个子方中，故 $\sum_{P\prec Q} M_P^3\ge c_K M_Q^3$。按滑动磁幂，$q_r/q_{r/D}\le C D^{-2\alpha}$，$\alpha>0$。先固定 $K$ 再取 $D$ 足够大，使
  $$
                 q_r M_Q^3\le\tfrac12
                               \sum_{P\prec Q}q_{r/D}M_P^3 .         \tag{5}
  $$

对全部方求和。(4) 右侧括号在每个非叶都非负，全树总和由望远镜至多 $L(h)$。(5) 右侧由左侧总和的一半吸收，叶片项至多 $q_1\sum_i w_i\le L(h)$。得到
$$
                       \sum_Q q_{\operatorname{side}(Q)} M_Q^3
                                                     \le C_D L(h). \tag{6}
$$
三点可能跨越子方的边界。对每个直径 $\le r$ 的三元组，若第一点在边长 $r$ 的 $Q$ 中，则另外两点都在 $Q$ 及其相邻子方中。每方的邻居数有固定上盖，故按此距离限制的三元组总质量至多 $C\sum_{\operatorname{side}(Q)=r} M_Q^3$，由三次幂凸性即可。将直径归到不小于它的最小 $D$ 幂，权 $q$ 至多损失固定倍数，(6) 给 $\mathcal E(w)\le C_D L(h)$。将 $w$ 缩小固定倍便得 (1) 右式。

## 不同格宽的同号源

把同一组 $h_i$ 从 $i$ 移到 $ki$，记新源为 $h^{[k]}$。固定 $k$ 时，两个三次核逐项可比。对全体 $k\ge1$，滑动幂给
$$
           c L(h)\le L(h^{[k]})\le C k^b L(h),\qquad b<3/4 .        \tag{7}
$$
确实，新的能量在 $c k^{-2b}\mathcal E$ 与 $\mathcal E$ 之间，重合点也符合。把新容量的可行权先移回旧网格，再乘 $c^{1/2} k^{-b}$ 即可。若已经得到每个固定倍率的同一指数 $\Delta$，也不能单凭正则变化把这里的全区间 $k^b$ 换成 $k^\Delta$。

以两层已翻到正方向的读数 $Z_i=\sigma_i+\tau_{ki}$ 为例，取递增奇测试 $F(Z)=\sinh(\sum h_i Z_i)$。由独立性与翻号，
$$
      \frac{\alpha(F)}{\beta(F)}
                           =\frac{L(h)}{L(h^{[k]})}\ge c k^{-b}.     \tag{8}
$$
非负线性组合仍有此下界，硬钉极限也可用。这里 $\alpha,\beta$ 是[磁荷比极值](extremum.md)中的泛函。此结论已覆盖任意密集的观察点，但还没有给任意递增读数，尤其不封闭于极值证明中的双向小扰动。因而 (8) 本身没有推出场律唯一性。
