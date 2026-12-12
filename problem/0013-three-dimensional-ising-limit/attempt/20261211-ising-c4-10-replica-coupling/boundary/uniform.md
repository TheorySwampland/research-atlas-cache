# 在同一份中面记录上选择法向速度与尺度

ising-c4-10 的 boundary 子任务。用 conic [二次对数预算 (1)](../conic/degree.md)、[定量分支 (1)](../conic/budget.md)、[逐层网格](../conic/mesh.md)、[法向模量 (1)](../conic/normal.md)和本目录的[角度比较](rotation.md)、[全阶连续模](action.md)、[变速图形 (2)](graph.md)的候选前提。这里同时检验所有倾角，给定中面后仍允许按该面选角和尺度。以下未得到从此检验到伸缩导数的反向估计。

## 同一序列上的量

若实际切线 $X$ 满足 $\Lambda(X)=+\infty$，取 conic 二次对数预算稿中保留法向模量的同一列 $U_n=T_{s_n}X,F_n$。仍有
$$
 \begin{aligned}
        &0\le \nabla_z F_n\le f(z)\quad\text{在所有实表上},\\
        &p_{U_n}(F_n)+d_{U_n}(F_n)+q_{U_n}(F_n)
                          +\|F_n\|_2\le C e^{-cn},\qquad
                                  b_{U_n}(F_n)\ge c ,
 \end{aligned}                                                      \tag{1}
$$
$f$ 为固定的非负光滑紧支概率窗，$F_n$ 作用于两独立副本 $X^{(n)},Y^{(n)}$ 的中面差。所有线性叶窗为同形同宽的平移，宽度至少 $e^{-C n^2}$。本页只使用这一对数多项式预算，其它固定幂亦可。下文省去 $n$ 写作 $X,Y,F$，$D=X_0-Y_0$，$v(h)=L_{U_n}(h)^2$。

对 $\nu=(a,b)$，$|a|+|b|\le1$，写 $d_\nu(z)=a\cdot z+b$。$U_{g_\nu}$ 只移动 $X$ 的实际位置。取固定充分小 $h_0>0$，令
$$
 \begin{aligned}
     Z(h,\nu)&=[U_{g_\nu(h/2)}F-U_{g_\nu(-h/2)}F]/\sqrt{v(h)},\\
     C(h,\nu)&=E[Z(h,\nu)^2\mid X_0,Y_0],\\
     J(h,\nu)&=\int |\nabla_z F(D)|^2\,
                 \frac{v(h d_\nu(z))}{v(h)}\,d^2z ,
                              &&0<h\le h_0 .
 \end{aligned}
$$
$v$ 按偶函数使用。这里 $C(h,\nu)$ 是一枚真实的条件方差，因为两份倾斜读数给定中面后同律。它们不一定条件独立。结论为
$$
 \boxed{\begin{aligned}
       &E\sup_{0<h\le h_0,\,\nu} C(h,\nu)\le C e^{-cn},\\
       &E\sum_{j=0}^\infty (1+j)^B
          \sup_{\substack{h_0 2^{-j-1}\le h\le h_0 2^{-j}\\ \nu}}
                      |C(h,\nu)-J(h,\nu)|\le C_B e^{-c_B n}
                                \qquad(B\ge0\text{ 固定}) .
 \end{aligned}}                                                      \tag{2}
$$
上确界在随机变量里面。用同一读数交换两层亦成立。没有把 $J$ 单独按无穷个时间档求和，因原始磁窗的一阶面积梯度在零时间仍有非零系数。

## 逐参数的两个界

第一式来自[全部角度 (1)](rotation.md)及[定量法向上盖 (1)](../conic/normal.md)，第二式在下面证明，
$$
 \begin{aligned}
       E[C(h,\nu)+J(h,\nu)]&\le C e^{-cn},\\
       E|C(h,\nu)-J(h,\nu)|&\le e^{C n^2} h^{1/32}.
 \end{aligned}                                                       \tag{3}
$$
两者都对 $h,\nu$ 一致。对第一式中 $J$ 只用 $v(h d_\nu)/v(h)\le C_f$ 在固定支撑上成立，以及 $E\int|\nabla_z F|^2\le\|f\|_\infty q(F)$。

令 $F=\Psi((D(f_i))_{1\le i\le N})$。上述定量列可取 $N$、各 $f_i$ 的二阶光滑范数、$\Psi$ 一阶二阶偏导的全实上盖都至多 $e^{C n^2}$。确实所有求积节点数乘积、有限字母选择、路径缩放常数的乘积均有该上盖，见[逐层网格](../conic/mesh.md)和[定量分支稿末节](../conic/budget.md#线性末端和有限求积)。在任一固定阶正次导数上只须沿固定数目的受导路径收费。可重复标注同一叶窗。

在公共投影平面上，正负半角图形的横坐标映射相同，和恒等的差及其一阶导数为 $O(h^2)$。投影后的窗 $f_{i,h}$ 满足 $\|f_{i,h}-f_i\|_\infty\le e^{C n^2} h^2$，支撑在稍大的固定紧片。两高度可写为 $\pm h a_h(z)/2$，$a_h$ 在该紧片有一致 Lipschitz 上盖且 $\|a_h-d_\nu\|_\infty\le C h^2$。从 $D$ 的窗坐标展开 $F$，令 $c_i=\partial_i\Psi((D(f_k))_k)$，并写
$$
       Q_h(l)=
       \int l(z)\,[X(z,h a_h(z)/2)-X(z,-h a_h(z)/2)]\,d^2z .
$$
由[变速图形高矩](graph.md#极限协方差与固定高矩)，投影窗的无量纲四次增量至多 $e^{C n^2}$，因每个单槽除以自身上确界后可用统一的固定紧片上盖。投影的 $O(h^2)$ 水平窗变化在同一归一下亦合格。故
$$
             \left\| Z(h,\nu)-\sum_i c_i Q_h(f_{i,h})/\sqrt{v(h)}
                         \right\|_2\le e^{C n^2}\sqrt{v(h)} .         \tag{4}
$$
平方再取条件均值，误差的一次范数仍至多同型。注意这里 $c_i$ 全由两份中面读出。

每个 $Q_h$ 给定 $X_0$ 后均值为零。由[变速图形 (2)](graph.md)的条件二次项，极化并将每个窗除以其上确界，
$$
 \frac1{v(h)}\left\|
        E[Q_h(l)Q_h(k)\mid X_0]-E[Q_h(l)Q_h(k)]
                                     \right\|_1
                        \le C\|l\|_\infty\|k\|_\infty h^{1/32}.      \tag{5}
$$
因第二层独立，在 (5) 中给定两份中面亦可。这说明即使后面乘 $c_i c_j$ 也可按绝对值代换，总费用至多 $e^{C n^2}h^{1/32}$。

## 横向近似单位的余项

对同一紧片内光滑窗 $l,k$ 有
$$
 \left|\frac{E[Q_h(l)Q_h(k)]}{v(h)}
          -\int l(z)k(z)\frac{v(h d_\nu(z))}{v(h)}\,d^2z\right|
                      \le C h\,\|l\|_{C^1}\|k\|_{C^1}.             \tag{6}
$$
在 $z,w$ 处，真实横向核取 $r=|z-w|$，为
$$
  2 K\!\left(\sqrt{r^2+h^2(a_h(z)-a_h(w))^2/4}\right)
     -2 K\!\left(\sqrt{r^2+h^2(a_h(z)+a_h(w))^2/4}\right).
$$
把 $a_h(w)$ 换为 $a_h(z)$。第一项改变至多 $C h^2 K(r)$，用 $-rK'(r)\lesssim K(r)$。第二项在 $r\le h$ 处改变至多 $C h K(r)$，直接以竖直差 $O(hr)$ 乘上 $C K(r)/r$。在 $r\ge h$ 处则用平方高度的差 $O(h^2 r)$，给 $C h^2 K(r)/r$。在固定紧片上的行和合计至多 $C h v(h)$。其中 $O(h^2)$ 项用 $h K(h)\gtrsim1$，远处用 $\int_h^C K(r)dr\lesssim h K(h)$，均得益于 $2\alpha>1$。

剩余核是[法向增量 (2)](increment.md#法向增量)的 $C_{h|a_h(z)|}$，行和精确为 $v(h a_h(z))$。由[一阶距离矩 (6)](conditional.md#条件协方差的总量与远尾)可把 $k(w)$ 换为 $k(z)$，费用仍是 $C h v(h)$ 乘窗范数。最后对有界 $a,b$ 有
$$
       |v(ha)-v(hb)|/v(h)\le C |a-b|^{2-2\beta}
$$
由径向积分及滑动幂。以 $d_\nu$ 换去 $a_h$ 时 $4-4\beta>1$，得 (6)。对 (4) 中各对 $f_{i,h},f_{j,h}$ 采用 (6)，再换回 $f_i,f_j$，与 (5) 一同使用便证 (3) 第二行。

## 将上确界移进期望

对每个二幂档换成 $h=s u$、$1\le u\le2$。由[全阶连续模 (1)](action.md)，$C(su,\nu)$ 在四个参数上有 $C^\gamma$ 版本，连续模的一次范数有统一常数上盖，其中 $\gamma>0$ 固定。$J(su,\nu)$ 同样成立，直接用 $v$ 的 Hölder 上盖、$sv'(s)/v(s)$ 有界及梯度的固定包络。对这两个函数之差，在步长 $\delta$ 的参数网上用 (3) 的较小一项 $\epsilon$ 估计每个网点的绝对一次矩。故该档上确界的期望至多
$$
                    C(\delta^{-4}\epsilon+\delta^\gamma).
$$
取 $\delta=\epsilon^{1/(4+\gamma)}$ 或一，得到固定正幂的改进。于是在第 $j$ 档，
$$
       E\sup |C-J|\le C\min\{e^{-c' n},\ e^{C' n^2}2^{-c'j}\}.
$$
在 $j=C''n^2$ 处分开求和，$C''$ 固定充分大，得 (2) 第二行。又 $E\sup_{h,\nu}J\le C_f q(F)$，故首行成立。

(2) 中逐样本所选参数只用来读取已经给定中面后的条件方差版本，并非声称可在条件化以后任意查看两侧完整样本再择取。令 $r_n$ 为最细窗宽度。上界表明，若能把相反伸缩的正向响应按上式左侧任意正幂控制，即使再付 $\exp(o(\sqrt{\log(1/r_n)}))$ 的损失，也足以由[单面单向判据](../plane/ratio.md)取得 Comparator C。这一反向控制尚缺。
