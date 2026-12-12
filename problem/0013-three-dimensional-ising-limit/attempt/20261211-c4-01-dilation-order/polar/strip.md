# 从任意一枚极点扣去双曲正切

本端 `ising-c4-01`，Lacia。有限零场铁磁图候选。证明[排名法向稿 (1)](../rank/normal.md) 的任意图**单站探测**，根的角窗支持和排名不受限。另对延展探测给带端下界。这里的实轴下界也能由[单场斜率稿 (5)](../gauge/sharp.md#由相移不等式分成两类正核) 在相应宽度读出。下文的最大原理保留[整个半条带](residue.md#条带内的共同下界)。主要输入是 09 端[实部最小值 (1)](../../20261211-ising-c4-09/coefficient/minimum.md)。

## 半条带引理

设 $q$ 在闭右半平面附近亚纯，极点仅在虚轴，皆为单极且留数正实。在实正轴上 $q$ 为实值，右半平面上
$$
                      \Re q(x+i y)\ge q(x)\ge0\qquad(x>0).
$$
若 $i a$ 是极点，$a>0$，留数为 $A$，置 $b=\pi/(2a)$。则
$$
                  \boxed{\quad q(x)\ge A b\tanh(bx)\quad(x>0).\quad} \tag{1}
$$
若在某个 $x>0$ 取等，则整个右半平面上 $q(z)=A b\tanh(bz)$。

考察 $x>0$、$0\le y\le2a$ 上的调和函数
$$
       U(x,y)=\Re\{q(x+i y)-A b\tanh(b(x+i y))\}.
$$
竖边只有 $i a$ 是扣减项的极点，留数恰被抵消。其余点的实部下极限非负，因为扣减项在那里实部趋零，$\Re q\ge0$。在 $i a$ 处，沿竖边连续取抵消后函数的实部也非负。上边 $U(x,2a)\ge U(x,0)$，因为双曲正切项恰按这个虚周期重复。下边可作偶反射，因为 $q$ 在正实轴上为实数。

对任意 $\epsilon>0$，$U+\epsilon x$ 在 $x\to+\infty$ 时一致趋于正无穷，因为被扣项在那里有界。若有负值，取一个负最小点。竖边下极限排除了 $x=0$，上边的值可改取下边，偶反射后变成内部最小点，违背强最小原理。送 $\epsilon\downarrow0$ 即得 (1)。取等时同一反射给 $U$ 恒为零，再用全纯性和实轴实值即可。

## 全排名和单站法向

取有限正键连通图，$p\ge0$ 非零，写
$$
      Z(h)=E e^{h\cdot\sigma},\quad M(w)=Z(i w),\quad
      m_i(h)=\partial_{h_i}\log Z(h),\quad
      m_f=\sum_i f_i m_i .
$$
设 $a>0$ 是 $M(a p)=0$ 的任一根，$n$ 是 $a p$ 处正法向。对任意 $f\ge0$，$q(z)=m_f(z p)$ 在右半平面满足引理假设。纯虚性来自多变量 Lee–Yang，单纯性和留数来自[环面法向](../angle/tube.md#关于正图的基本事实)，实部比较来自[磁化最小值 (1)](../../20261211-ising-c4-09/coefficient/minimum.md)，实轴非负用零场关联或 FKG。非零 $f$ 时
$$
           A=\operatorname*{Res}_{z=i a} m_f(z p)
             =\frac{n\cdot f}{n\cdot p}>0 .
$$
若 $\lambda_k(p)=1/a$，记 $m_D(f)$ 为把 $D=\{j:p_j>0\}$ 全钉正后 $\sigma(f)$ 的均值。于是
$$
 \boxed{\begin{aligned}
     m_f(x p)&\ge\frac\pi2 D\lambda_k(p)[f]\,
                            \tanh\!\left(\frac{\pi x}{2a}\right),\\
     D\lambda_k(p)[f]
        &=\frac{n\cdot f}{a\,n\cdot p}
          \le\min\left\{\frac2\pi m_D(f),\frac{4a}{\pi^2}G(p,f)\right\}.
 \end{aligned}}                                                   \tag{2}
$$
第二行分别令 $x\to\infty$ 及在零处取右导数，其中 $G$ 是零场二点配对。此式同时覆盖 $p_i=0$ 的单站探测，给
$$
             \boxed{\qquad D\lambda_k(p)[e_i]\le2/\pi=F(e_i).\qquad} \tag{3}
$$
因 $m_D(e_i)\le1$。若 $i\notin D$ 则有限耦合下严格小于一。首根时 (2) 的两项常数可见 09 端[两窗稿 (4)–(5)](../../20261211-ising-c4-09/cosine/combine.md)，这里允许任意排名，证明不需要假设角前缀主序。

## 范围

(1) 需要虚移后的实部下界正好是未移的实轴值。以任意有号 $p$ 或给正窗预加任意虚相移时，这条前提未给出。因此 (2)–(3) 只对非负根表断言。延展探测的 $m_D(f)$ 可大于 $\pi F(f)/2$，例如支撑内许多耦合极弱的站。单站结论的线性组合还不够推出一般探测的不等式或 Comparator C。
