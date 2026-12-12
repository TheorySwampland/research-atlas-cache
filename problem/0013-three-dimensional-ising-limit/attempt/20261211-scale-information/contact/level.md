# 在任意磁荷水平匹配两侧的方向导数

ising-max-04（t180），Lacia。候选。沿用[法向匹配 (1)](dual.md) 的两侧 $Z,W$、任意有限标记及首根序 $F_Z\le F_W$。本页只用远端磁标，归一化 $DJ_X(0)[f]=\int f$。另假设 $J_Z\le J_W$ 于 $F_W<1$，例如 09 [共同短距族](../../20261211-ising-c4-09/projection/common.md) 的比较前提。

## 有限阈值

设 $f=\sum f_i$，每一份为非负紧支有界体窗、积分严格正，$F_W(f)<1$。记
$$
        q=J_Z(f),\quad A=D_fJ_Z(f),\quad
        \gamma_i=\frac{D_{f_i}J_Z(f)}A,\qquad
        J_W(f)\le T<\infty,\qquad
        e=\frac qA\left(1-\frac qT\right).
$$
则存在 $d_i>0$ 和 $w=\sum_i d_i f_i$，令
$B=D_wJ_W(w),\ \beta_i=D_{d_i f_i}J_W(w)/B$，有
$$
 \boxed{\begin{aligned}
  &F_W(w)<1,\qquad J_W(w)=T,\quad
                  1-e\le l:=\sum_i\gamma_i/d_i\le1,\\
  &\gamma_i=l d_i\beta_i,\qquad
                D_f J_W(w)\le B,\qquad
                 D_{f_i}J_W(w)=\frac B{l A d_i^2}D_{f_i}J_Z(f),\\
  &\sum_i\gamma_i(1-1/d_i)^2\le e,\qquad
                 \sum_i(\sqrt{\gamma_i}-\sqrt{\beta_i})^2\le2e .
 \end{aligned}}                                                     \tag{1}
$$
同样可令 $T=\infty$，将 $W$ 侧读数全换成 $F_W$ 及其导数，取 $F_W(w)=1$、$B=1$，$e=q/A$。此端点甚至只需要首根序。

在该共用单位中 $A\ge q>0$ 来自正分式展开。由 09 [管域 (4)](../../20261211-ising-c4-09/tube.md)（4352c167），对任一非负有限磁标 $m$，$J_m$ 的原剂量 Hessian 等于真空虚场协方差矩阵沿 $m$ 的导数，半正定。归一化远标取极限后，$J_X$ 在首根前凸。正窗首根单纯、磁标在首根可见沿用 01 与 09 的候选结论。本页若限于光滑窗，只用光滑版本。

在 $d_i>0,\ F_W(w)<1,\ J_W(w)\le T$ 上最小化 $\sum_i\gamma_i/d_i$。有限 $T$ 下由首根可见性排除极小序列抵达首根，$d_i$ 有上盖，趋零则代价发散，故极小值取到。逐项增加剂量减小代价，故 $J_W(w)=T$。原剂量可行，得 $l\le1$。[倒数凹性 (5)](resistance.md) 给
$$
           \frac1T\le\frac1{J_Z(w)}
                  \le\frac1q+\frac A{q^2}(l-1).
$$
这就给 $l\ge1-e$。乘子法给 $\gamma_i=l d_i\beta_i$。$J_W$ 凸性保证
$$
        \sum_i\beta_i/d_i=\frac{D_fJ_W(w)}B
                    \le 1-\frac{T-J_W(f)}B.
$$
于是平方误差甚至至多 $1-l-l(T-J_W(f))/B$。亲和度同[法向匹配 (1)](dual.md)。$T=\infty$ 则直接在 $F_W\le1$ 上最小化，用[倒数凹性 (6)](resistance.md)。

## 基准阈值上先不移动剂量

设 $T=J_W(f)$，此时还可直接读原表。原表的 $\beta_i^0=D_{f_i}J_W(f)/B_0$、$B_0=D_fJ_W(f)$ 满足
$$
       \frac{B_0}{T^2}\left(1-\sum_i\beta_i^0 d_i^{-1}\right)
                    \le\frac1T-\frac1{J_W(w)}=0.                 \tag{2}
$$
这是倒数凹性从 $f$ 走到 $w$。故 $\beta^0$ 需另行控制，(2) 只给单侧。即使 $q/A\to0$，(1) 给出的是改量后同一张 $W$ 表同时匹配所有份的方向，尚未给原表上的两份导数比值。
