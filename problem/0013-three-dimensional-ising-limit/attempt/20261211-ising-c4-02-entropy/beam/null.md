# 迹点的薄零面相位与两种热时

Lacia，ising-max-02。对题定模型任一满足 $G_X\equiv0$ 的实际切线，采用[质心环 (1)](annulus.md)证明中的单纤维消失式、[全偶严格首项 (1)](../tile/even.md)、[真实光荷的单位和剖面](../balance/ward.md)及[正长度常项 (1)](../balance/zero.md)。不需要不变测度、迹谱下盖或光荷对高阶能量图的稳定性。

## 任意二次消失剖面

令 $D=(1+M^2)^{1/2}$，$W_l=J_\ell[M^2\chi(lM)]$，$0<l\le1$，其中 $\chi$ 为偶 Schwartz 窗。$\chi(0)$ 可任意。若 $|g(x)|\le B x^2$ 为 Borel 函数，则有
$$
 \boxed{\quad
       c_X(\mu(g) W_l)=0,\qquad
       \|D^{-r}\mu(g) W_l\|
                 \le C_{r,\eta,\chi} B\,l^\eta ,
       \qquad r>1/2,\quad
       0<\eta<\min(r-1/2,\eta_{\rm even}).
 \quad}                                                            \tag{1}
$$
第一式在[环带稿 (1)](annulus.md)的证明中，对余弦时间紧窗并不需要除以 $a_X$，不需要选定 $\pi$。确实该证明先单独用 $c_X(\nu(q)L_p^{\rm tr})=0$，再用每份 $M^2\phi$ 质量窗的零值，得到任意有界 Borel 剖面的消失。$|\mu(g)|\le B\Lambda^2$ 及有限长度支撑允许去掉剖面上端。

更一般地，若 $w$ 支在 $\Lambda\le h$ 且 $c_X(w)=0$，则
$$
              \|D^{-r}w\|\le C h^{1/2+\eta}\|w\| .
$$
这是在 $M\le1$ 和 $1<M\le h^{-1}$ 的各二幂带用全偶首项，后者费用求和只需 $r>1/2+\eta$。更高带直接用乘子模，$h>1$ 同样直接。对 $\chi$ 在余弦时间宽为一的各片 $\chi_k$，$\mu(g)W_{l,k}$ 支在 $\Lambda\le l(k+2)$，真空腿质量上盖给
$$
             \|\mu(g)W_{l,k}\|
                        \le C_N B\, l^{-1/2}(1+k)^{-N}.
$$
每片都保留 $M^2$ 因子，故都有零系数。按上一式可和，得到 (1)。对 $\chi$ 的费用只读固定有限阶 Schwartz 半范数。

还得到任意悬殊热时的无频率限制估计。用[纵向稿](longitudinal.md)的 $V_t=J_\ell[M^2e^{-tM^2}]$，任意 $0<s\le t$，
$$
 \boxed{\quad
   |\langle V_t,\mu(g)V_s\rangle|
       \le C B\, t^{-3/2}(s/t)^{\eta/2}
                   \qquad(0<\eta<\eta_{\rm even}).
 \quad}                                                            \tag{2}
$$
确实先换成长度单位 $\sqrt t$，两腿各提出 $t^{-5/4}$，剖面多 $t$，再用 (1) 与 $V_1$ 具有任意质量图。两端允许任意固定阶对数导数。任一有界 $C^2$ 剖面只需扣除 $g(0)$ 乘原来的内积，常数改为 $\|g''\|_\infty/2$，因为 $\mu(x)=0$。

## 零面的真空腿

用 $b$ 适配标架和外横坐标 $Y$，真实光荷为
$H_f=b\mu(f(Y+\cdot))$。$f$ 实且二阶导数有界，允许二次增长。对任意 $b>0,Y\in\mathbb R$，有
$$
  \boxed{\quad
  \left\|D^{-r}
        (e^{iH_f}-e^{ibf(Y)})W_l\right\|
      \le C\left(
           b\|f''\|_\infty l^\eta+
           b^2\|f''\|_\infty^2 l^{3/2}\right) .
  \quad}                                                            \tag{3}
$$
先提出 $e^{ibf(Y)}$。余相位的一阶项用 (1)，高阶余项不用质量图，因为
$|H_f-b f(Y)|\le b\|f''\|_\infty\Lambda^2/2$，
$\|\Lambda^4 W_l\|\le C l^{3/2}$ 由同一分片求和。所有这些乘子彼此交换，未将 $D^{-r}$ 移过位置剖面。

因此沿零面真迹点的正规化真空腿 $-W_l$，乘任意外窗 $a(b,Y)$ 满足 $(b+b^2)a\in L^2(db\,dY/b)$ 后，两种相位之差趋零于 $D^{-r}$ 图。若还要各腿分别是普通向量，可另取 $a$ 本身二次可积。此处正是迹点质量增长 $5/2$ 的临界相消。仅用真长度平方上盖，未取零系数时右侧一阶项一般只能估到 $O(1)$。本式没有把未正则化的零面 $\Theta$ 声称为算子，也未把真空腿等号延伸到两任意图域向量。
