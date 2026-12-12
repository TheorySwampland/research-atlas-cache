# 有界径向能量已足以控制初值的长度增长

ising-10，Lacia。采用[交叉型](radial.md)的入口数据，t16y [长度密度与自由极小元 (1)–(4)](../../20261211-scale-rigidity/lacunary/density.md)、[零频迹 (1)–(5)](../../20261211-scale-rigidity/lacunary/ims.md)、02 [位置乘子强连续 (1)](../../20261211-ising-c4-02-entropy/infinite/operator.md)、[共同磁测试](../../20261211-ising-c4-02-entropy/infinite/weak.md)、t16w [零长度排除](../../20261211-conformal-locality/midpoint/exclude.md)和各自候选输入。由同 t16v、t16y 的讨论得到以下加强。这里**无需**自由变分取等。

## 量词

在题定模型任意实际切线 $X$ 上，取任一标定一的调和初值 $C$，设 $d\nu=d\|C_{\le r}\|^2=w(r)dr$，$\Phi=I1$。$w$ 的坐标是 $r=\Lambda$。记
$$
 \begin{aligned}
   h_X(t)^2&=K_X(1/t)/t,\qquad
   n_X(t)=\int\frac{t^2}{m^2+t^2}d\rho_X(m)\asymp h_X(t)^2,\\
   D_w(t)&=\min_{g(0)=1}\int(|g'|^2+t^2|g|^2)w\,dr,\qquad
   B_X(t)=\frac{n_X(t)D_w(t)}{t^2}\ge1 .
 \end{aligned}
$$
最小值取 t16y 的完整径向型域。对任意 $B\ge1$，存在 $0<c_B\le1,\ C_B<\infty$，**共同用于全部** $X,C,t>0$，使
$$
 \boxed{\qquad
   B_X(t)\le B\quad\Longrightarrow\quad
               n_X(t)\nu([0,c_B/t])\le C_B .
      \qquad}                                                       \tag{1}
$$
另有反向的
$$
             B_X(t)\le2n_X(t)\nu([0,1/t]) .                         \tag{2}
$$
故在任一族上，$B_X(t)$ 对所有 $t$ 的共同上界与 $h_X(1/R)^2\nu([0,R])$ 对所有 $R$ 的共同上界等价。前者送到后者时取 $t=c_B/R$，用定倍可比。只在一列 $t\downarrow0$ 有界则只给相应一列长度。没有假设 $\nu$ 的统一加倍性。

## 用同一枚磁点迹检验集中

取极小元 $g_t$，按 t16y 正密度稿 (4)，$g_t>0$ 严格递减，$j_t=-w g_t'>0$，$j_t(0)=D_w(t)$，$j_t'=-t^2w g_t$，所以
$$
                 \int g_t w\le D_w(t)/t^2 .
$$
令 $v=\sqrt{n_X(t)}g_t(\Lambda)C$，则
$$
        \|v\|^2+\|Mv/t\|^2=B_X(t),\qquad
                    \langle\Phi,v\rangle=\sqrt{n_X(t)} .
                                                                    \tag{3}
$$
所有 $l>0$ 都有
$$
        \|\mathbf1_{\Lambda\ge l}v\|^2
              \le B_X(t) g_t(l)
              \le \frac{B_X(t)^2}{n_X(t)\nu([0,l])}.
                                                                    \tag{4}
$$

把 (3) 等距换到 $Y=X^{[t]}$，记向量为 $\widetilde v$。内部质量是 $M/t$，长度是 $t\Lambda$，磁定标给
$$
  |\langle\Phi_Y,\widetilde v\rangle|
       =\sqrt{n_X(t)}/h_X(t)\ge a>0,\qquad
  \|(1+M_Y^2)^{1/2}\widetilde v\|\le\sqrt B .
$$
这里 $a$ 为共同常数。对固定足够大的 $T=T_B$，取 $0\le\chi\le1$，偶光滑紧支且在 $[-1,1]$ 上为一。由磁谱累计幂，
$$
    \|(1+M_Y^2)^{-1/2}(1-\chi(M_Y/T))\Phi_Y\|^2
         \le C T^{-2+2(\beta-1/2)} .
$$
所以可用 $v_Y^*=I_Y[\chi(m/T)]$ 取代 $\Phi_Y$，配对绝对值仍至少 $3a/4$。

这族磁测试有统一的小长度尾
$$
             \lim_{c\downarrow0}\sup_Y
                 \|\mathbf1_{\Lambda_Y<c}v_Y^*\|=0 .               \tag{5}
$$
为证，取 $Y_i\to Y$，给内部向量张量固定紧支单位外波后视为普通强收敛测试。设 $p(x)=x^2/(1+x^2)$，则 $0\le\mu(p)\le\Lambda^2$，且在正长度上其核为零。以连续区间截断支在 $[0,2d]$、$[0,d]$ 上为一，先按 $c^2\le d$ 以此截断 $\mu(p)$ 作用的范数作上盖，后取 $i\to\infty$ 用 02 的有界剖面强连续与多项式逼近，再取 $d\downarrow0$ 及无零长度。由实际切线紧性得 (5)。没有使用锐长度投影的强连续性。

取 $c_B$ 使 (5) 乘 $\sqrt B$ 至多 $a/4$。由 $\sup_Y\|v_Y^*\|<\infty$，得 $\|\mathbf1_{\Lambda_Y\ge c_B}\widetilde v\|\ge c'_B>0$。用 (4) 得 (1)。(2) 直接试探 $g=(1-tr)_+$。

## 对前段增长的后果

* 若 t16v [位移差的稀疏小值 (1)、(3)](../../20261211-tangent-uniqueness/harnack/rotation/history.md)的全一假设与位移差有界列给出一枚 $C$，则其 $B_X(t)\to\infty$ 于 $t\downarrow0$。确实该稿的过去幂反测给 $h_X(1/L)\|C_{\le3L}\|\ge c L^\eta$，$\eta>0$。代入 (1)，每个固定的 $B$ 都不可能在趋零列上成立。不从这个证明主张 $B_X(t)$ 有幂增长。
* 若 t16y [自由变分 (1)](../../20261211-scale-rigidity/lacunary/reduce.md)于一个参数取等，则 $B_X(t)=1$ 对所有参数成立。此情形 (1) 和正密度稿 (2)–(3) 给
$$
   \boxed{\begin{aligned}
     \int_0^R w(r)dr &\asymp h_X(1/R)^{-2},\\
     \int_0^R w(r)^{-1}dr &\asymp R^2 h_X(1/R)^2
                                       \qquad(R>0).
   \end{aligned}}                                                   \tag{6}
$$
常数共同用于这个分支。具体先有第一行上界，在正密度稿 (2) 中取 $t=c/R$ 及固定充分小的 $c$，严格滑动下幂保证 $n_X(t)\nu([0,R])\le1/2$，即得第二行上界。下界由 Cauchy。相同推理适用于 $B_X$ 有共同上界的情形。没有得到任意子区间的同型界。
