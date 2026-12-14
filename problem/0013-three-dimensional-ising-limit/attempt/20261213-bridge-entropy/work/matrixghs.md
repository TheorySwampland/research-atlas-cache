# 铁磁 Ising 的矩阵场序与临界热核的条件负定性

## 1　允许任意有号读数的有限图定理

任意有限图、任意有限 $J_{ij}\ge0$，令
$$
     d\mu_h(\sigma)\propto
     \exp\left(\sum_{i<j}J_{ij}\sigma_i\sigma_j+\sum_i h_i\sigma_i\right),
      \quad \sigma_i=\pm1,\qquad
     C(h)=\operatorname{Cov}_h(\sigma,\sigma).
$$
下文 $\succeq$ 表实对称矩阵的半正定序。对任意实场 $x,y$，有
$$
              \boxed{\quad |x_i|\le y_i\ (\forall i)
                        \Longrightarrow C(x)\succeq C(y).\quad}    \tag{1}
$$
特别地，每个单点磁化 $m_i(h)$ 在非负正交锥上**联合凹**，而且
$$
     -\nabla^2 m_i(h)\succeq
      \frac{2m_i(h)}{1-m_i(h)^2} C(h)e_i e_i^\top C(h),
                        \qquad h\ge0 .                            \tag{2}
$$
这里 $e_i$ 是第 $i$ 个坐标向量。故在真空，记 $X_f=\sum f_j\sigma_j$，有
$$
       \boxed{\quad -\kappa_4(X_f,X_f,\sigma_i,\sigma_j)
                 \ \ge\ 2 C(0)_{ij} (C(0)f)_i^2\ge0 .\quad}       \tag{3}
$$
可交换 $i,j$ 另得一个下盖。每式里的 $f$ 都允许任意正负混合。此处不能由 GHS 的逐项符号直接作有号求和。证明只用有限图代数与零场正权展开，不用临界候选前提。本页为纸面候选，不作文献首创性断言。

## 2　对一个顶点取 Schur 补

按顶点数归纳证明 (1)，空图显然。先把 $x_i$ 限制到 $\pm y_i$。确实，固定其余场，按 $\sigma_i$ 条件化。任意固定线性读数的方差是 $p=E_x\sigma_i$ 的凹二次函数，因为条件一、二阶矩的平均都仿射，且 $p$ 随 $x_i$ 递增。因此每个坐标上的最小值在端点达到，逐坐标取即可。这个化简逐读数用，无须同一个端点实现所有读数的最小值。

在顶点数固定的归纳步中，对 $y$ 的非零坐标数再归纳。全零时显然。选 $y_i>0$，同时翻转整份 $x$ 如有必要，令 $x_i=y_i=u$。保持两份场中的其余坐标不变，允许 $0\le u<\infty$。写
$$
       p=E_x\sigma_i=\tanh(u+a),\qquad
       q=E_y\sigma_i=\tanh(u+b).
$$
偏移 $a,b$ 只由其余场和耦合决定。在 $u=0$ 由内层归纳得 $C(x)\succeq C(y)$，看 $ii$ 元即知 $|a|\le b$，这里 $b\ge0$ 由非负场高温展开。于是 $p\le q$，$v=1-p^2\ge w=1-q^2$。记 $\tau=\tanh(b-a)\ge0$，则
$$
              q=\frac{p+\tau}{1+\tau p}                             \tag{4}
$$
为 $p$ 的凹函数。

把 $\sigma_i$ 排第一，记其余自旋的条件均值为 $d_x+B_x\sigma_i$，条件协方差为 $A_x^0+A_x^1\sigma_i$，同样定义 $y$ 的量。所有这些系数均与 $u$ 无关。有
$$
      C(x)=\begin{pmatrix}0&0\\0&A_x^0+p A_x^1\end{pmatrix}
                  +v\binom{1}{B_x}\binom{1}{B_x}^{\!\top},
$$
$C(y)$ 同式换 $p,v$ 为 $q,w$。删去顶点 $i$ 后，$y$ 的两种条件场是 $y_{-i}\pm J_{-i,i}$。由外层归纳，
$$
                 A_y^1\preceq0,\qquad
           A_x^0+A_x^1\succeq A_y^0+A_y^1 .                         \tag{5}
$$
第一式用 $|y_{-i}-J_{-i,i}|\le y_{-i}+J_{-i,i}$，第二式用 $|x_{-i}+J_{-i,i}|\le y_{-i}+J_{-i,i}$。

当 $v>w$ 时，对差矩阵取第一项的 Schur 补。所需非负性恰是
$$
     D(p)=A_x^0+pA_x^1-A_y^0-qA_y^1
            -\frac{vw}{v-w}(B_x-B_y)(B_x-B_y)^\top\succeq0 .        \tag{6}
$$
关键在于这个矩阵关于 $p$ 凹。前四项由 (4)、(5) 即得。最后一个系数有
$$
  \frac{vw}{v-w}
   =\frac{1-\tau^2}{\tau^2}
     \left[-1+\frac1{1+\tau p-\sqrt{1-\tau^2}}
                +\frac1{1+\tau p+\sqrt{1-\tau^2}}\right].
$$
由 $w/v=(1-\tau^2)/(1+\tau p)^2<1$，两个分母都正，所以系数凸，前置负号恰给凹性。在 $u=0$ 由内层归纳得 (6)，$u\to\infty$ 时系数趋零，由 (5) 得另一端。凹性即给中间全部值。

若 $u=0$ 时 $v=w$，差矩阵在该端半正定且第一对角元为零，因此第一行全零，$B_x=B_y$。此时对所有 $u$，外积项之差是同一外积乘 $v-w\ge0$，只需对 (6) 的前四项作刚才的端点凹性论证。这也包括 $\tau=0$。至此双归纳完成。

## 3　负的三、四阶矩阵

在 $h\ge0$ 重新用第 2 节的条件分解，令 $p=m_i(h)$，$v=1-p^2$，$B=B_h$。对 $h_i$ 求导，注意 $C(h)e_i=v(1,B^\top)^\top$，有
$$
 -\partial_{h_i} C(h)=
   \begin{pmatrix}0&0\\0&-v A_h^1\end{pmatrix}
       +\frac{2p}v C(h)e_i e_i^\top C(h).
$$
第一项由 (1) 在去点图上非负。左边正是 $-\nabla^2 m_i(h)$，给 (2)。取 $h=t e_j$，两边在零场为零，除以 $t$ 后送 $t\downarrow0$ 即得 (3)。

(1) 在固定有限支撑场和有限读数上可直接取无限体积自由极限。也可先按原格给宏观正负场，再沿实际切线取极限。在[磁针稿第 4 节](pinforce.md)所用的磁窗收敛和 Wick 指数矩条件下，(1) 对平面或体磁窗倾斜的极限协方差同样成立，场密度的比较逐点进行。即使只取真空，只要所用窗有四阶矩收敛，(3) 也给出对任意实磁窗 $f$、非负磁窗 $g,h$ 的
$$
                 -\kappa_4(X_f,X_f,X_g,X_h)\ge0 .                  \tag{7}
$$
右端的单点额外项在这种换单位下未必留下严格下盖。混合正窗槽可取相离的点，只需与其余支撑分离。

## 4　热插入给出一个负型距离

沿用[等腰稿 (6)](bisector.md)的短弦输入及[热臂严格余幂](quartic.md)和分离磁点差分。只用临界短弦的热行。固定任一实际切线，取 $x$，记
$$
         q_x(y)=\langle X(x)X(y)\rangle>0,\qquad
         L_x(y,z)=\langle\epsilon(x) X(y)X(z)\rangle
                      \quad(y,z\ne x,\ y\ne z).
$$
热方向采用短弦正系数定向。则
$$
  \boxed{\qquad
       \iint L_x(y,z) f(y) f(z)\,dy\,dz\le0
         \qquad\text{若}\quad \int q_x(y) f(y)\,dy=0 .\qquad}       \tag{8}
$$
$f$ 可取支撑避开 $x$ 的实光滑紧支面窗或体窗。

确实，对 $u=x-se_i/2,v=x+se_i/2$ 用 (7)，展开累积量，
$$
   \operatorname{Cov}(X(u)X(v), X_f^2)
            \le 2\langle X(u)X_f\rangle\langle X(v)X_f\rangle .
$$
在给定消去下，右边为 $O(s^2)$。对三个方向平均，左边由[短弦 (6)](bisector.md)为
$$
   q(s)a(s)\big[\langle\epsilon(x)X_f^2\rangle+O(s^\delta)\big].
$$
这里 $q(s)\gtrsim s^{-2\alpha}$，$a(s)\gtrsim s^{d_+}$，$\alpha>1/2$、$d_+<2$，故 $s^2=o(q(s)a(s))$。得 (8)。

设 $L_x(y,y)=0$。这样给出连续核。确实热插入在小球上先作有界外代表，另两磁点趋近时用[热臂余幂](quartic.md)传到固定正距得 $|L_x(y,z)|\lesssim |y-z|^\gamma$，局部一致。于是
$$
               d_x(y,z)^2=\frac{L_x(y,z)}{q_x(y)q_x(z)}
$$
是 Hilbert 空间中的平方距离，允许不同点重合。证明是用小概率窗近似点质量，各窗先除以窗上 $q_x$ 的平均，使消去严格成立。由 (8)，对任意 $\sum c_j=0$ 有 $\sum c_j c_k d_x(y_j,y_k)^2\le0$。固定一点 $o$ 后，核
$$
       \frac12[d_x(y,o)^2+d_x(z,o)^2-d_x(y,z)^2]
$$
遂半正定，取 Gram 空间即可。这项结论对全部空间构型成立。特别地，任意有限组磁针的热核矩阵至多有一个严格正特征值。

本页得到真实铁磁场的有号探针比较。它约束热标量。为抽出[磁针稿 (3)](pinforce.md)的无迹方向，还要将两个正的针向比较相减。(8) 未说明相减后仍有矩阵序，也未解决 C。
