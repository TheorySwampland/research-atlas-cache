# 正负两半底壁交线的二次幂

原格最近邻三维临界 Ising。取半空间 $\mathbb H=\{(i,j,n)\in\mathbb Z^3:n\ge1\}$，保留内部各键，在第一层施加实场，绝对值不超过 $\beta_c$。写 $e=(0,0,1)$，$z_n=(0,0,n)$，$e_j=(0,j,1)$。考虑场
$$
     h(i,j)=
     \begin{cases}
         +\beta_c,&i<0,\\
         t_j,&i=0,\\
         -\beta_c,&i>0,
     \end{cases}
                  \qquad |t_j|\le\beta_c .
$$
以 $*$ 表 $t_j\equiv-\beta_c$，相当于在零层 $i<0$ 全钉正、$i\ge0$ 全钉负。以 $h(t)$ 表 $t_j\equiv t$。写 $\Gamma_h$ 为截断二点，$a_v^h(r)$ 为给定以 $v$ 为心半宽 $r$ 的侧顶壁时该点条件磁化的最大振幅。$g_n=\sqrt{G(0,n e_3)}$ 是零场全格单位。

输入为 ising-c4-05 [逐图样贴壁比较 (1)–(2)](../../../20261211-ising-c4-05/wall.md)、[两段相乘 (5)、(7)–(9)](../../../20261211-ising-c4-05/second.md)、[正壁 (1)–(2)](../../../20261211-ising-c4-05/positive.md)及 t13t [严格自由壁臂](../../../20261211-conformal-locality/surface/arm.md)，自由壁上幂记为 $p>1$。还用 05 端[底图样的对数混差 (1)](../../../20261211-ising-c4-05/evolution/distortion.md)。各自保持候选状态。这里不假定尺度律。

## 结论

所有这样的 $h$，各 $r,n\ge1$，$j,k\in\mathbb Z$，有
$$
 \boxed{\begin{aligned}
             a_{e_j}^h(r)&\asymp r^{-2},\\
        \Gamma_h(e_j,e_k)&\asymp(1+|j-k|)^{-4},\\
        \Gamma_h(e,z_n)&\asymp n^{-2}g_n .
       \end{aligned}}                                               \tag{1}
$$
常数与中间整行的场无关。第三式的高端可水平移动 $O(n)$。在 $*$ 背景令 $m_*(i,n)=E_*\sigma_{(i,0,n)}$，则
$$
              m_*(i-1,n)-m_*(i,n)\asymp_L g_n/n
                                 \qquad(|i|\le L n) .              \tag{2}
$$
另有与格宽列无关的正连续函数 $c(t)$，$c(-\beta_c)=1$，使
$$
       \frac{\Gamma_{h(t)}(e,w)}{\Gamma_*(e,w)}
                           =c(t)+O_L(n^{-\epsilon})
      \quad(w=(i,j,n),\ |i|+|j|\le L n).                           \tag{3}
$$
这里的 $c(t)$ 比较同一格距下改变一行后的系数，未断言 $\Gamma_*(e,z_n)n^2/g_n$ 取全列共同极限。

## 一条直线上的对数影响可和

先允许第一层场逐站任意取在 $[-\beta_c,\beta_c]$。对第一层 $v=(i,j,1)$，$l=1\vee|v-e|_\infty$，有
$$
       \left|\partial_{h_v}\log \Gamma_h(e,w)\right|
                           \le C_L l^{-p}
      \quad (w=(i',j',n),\ |i'|+|j'|\le L n).                      \tag{4}
$$
这是[05 端对数差 (3)](../../../20261211-ising-c4-05/evolution/ratio.md)的连续场用法。列出带偏移的核对。由逐图样贴壁及内点 Harnack，
$\Gamma_h(e,w)\asymp_L a_e^h(n) g_n$。分子为 $E_h[X_e X_v X_w]$，其中 $X$ 是减去自身均值后的自旋。

若 $l\le c_0 n$，$c_0$ 充分小，给出原点半宽 $s=4l+4$ 的侧顶壁。条件二点及 FKG 如[05 端两站差 (3)](../../../20261211-ising-c4-05/evolution/hessian.md)给
$$
        E_h|E_h[X_e X_v\mid\Sigma_s]|
                 \le C a_e^h(l)a_v^h(l).
$$
这里也可在 $e,v$ 两侧先用不交的小半盒预测，并用固定倍振幅比较。贴壁根振幅至多 $C l^{-p}$，由任意共同实场差比较与自由壁臂。另一侧
$$
                \sup |E_h[X_w\mid\Sigma_s]|
                          \le C_L\Gamma_h(e,w)/a_e^h(l).
$$
在 $w=z_n$ 时是[两段 (7)–(9)](../../../20261211-ising-c4-05/second.md)。水平移 $O(n)$ 后仍成立，可在给定内壁的全正与全负之差上用清洁盒 Harnack。具体把内壁接成一枚自旋，条件差为其与 $w$ 的协方差除以该自旋方差再乘二，内壁外共同实场保留。[中转 (2)](../../../20261211-ising-c4-05/relay.md)在高度 $n$ 沿固定步数的链比较这两个 $w$，共同方差消去。乘起即得 (4)。

若 $l>c_0 n$，用半宽分别为小固定倍 $n,l,n$ 的三个不交盒预测 $e,v,w$。当 $n$ 足够大，$w$ 离底面至少 $n/2$，故相应振幅上盖为 $C a_e^h(n), C l^{-p}, Cg_n$，相乘即可。$n$ 有界时只须在远 $v$ 作预测，分母用有限有界路径下盖。$v=e$ 也可直接用单站场改变公式。证明了 (4)。

沿 $i=0$ 对 (4) 求和。对该行任意两种场，有
$$
    \Gamma_h(e,w)\asymp_L\Gamma_{h'}(e,w),\qquad
    \left|\log\frac{\Gamma_h(e,w)}{\Gamma_{h'}(e,w)}\right|
                \le C_L M^{1-p}\quad
                  (h=h'\text{ 于 }|j|\le M,\ M\ge1).               \tag{5}
$$
先变有限集再耗尽，半空间 Gibbs 唯一性由任意实场差比较和原格零自发磁化给出。取 $w=z_n$ 即有 $a_e^h(n)\asymp a_e^*(n)$。沿 $j$ 平移原点结论不变。

为证 (3)，只改 $|j|\le M=\lfloor\sqrt n\rfloor$，尾误差用 (5)。对任意两个高度 $n'\ge n$ 及相应 $w,w'$，有限行段的协方差改动之比由[对数混差 (1)](../../../20261211-ising-c4-05/evolution/distortion.md)控制在 $1+O((M/n)^\gamma)$ 内。于是整行比依 $n$ 一致 Cauchy，极限与方向无关。连续性由 (4) 逐 $t$ 积分及一致可和直接得到。

## 行位移及两维求和

把 $i=0$ 整行的场从 $-\beta_c$ 改到 $+\beta_c$。因为终态是原图样沿第一轴平移一格，故
$$
   m_*(i-1,n)-m_*(i,n)
        = \int_{-\beta_c}^{\beta_c}\ \sum_{j\in\mathbb Z}
                    \Gamma_{h(t)}(e,(i,j,n))\,dt .                 \tag{6}
$$
可先在有限行段同时改场，此时求和中高端为 $(i,0,n)$，低端为 $e_j$。若 $d=n+|i|+|j|$，[两段稿 (5)](../../../20261211-ising-c4-05/second.md)与 (5) 给出一致上盖
$$
               C a_e^*(d) g_n(n/d)^p .
$$
有限段场也在 (5) 的范围内，$a_e^*(d)\le C d^{-p}$ 已足够对 $j$ 求和。故可送行段极限，利用沿 $j$ 平移不变性得到 (6)。

令 $m_+(n)$ 为完整正底壁上高度 $n$ 的磁化。沿第一轴把底壁的分界送至无穷给 $\lim_{i\to\mp\infty}m_*(i,n)=\pm m_+(n)$，由半空间唯一性。对 (6) 求和得
$$
  \boxed{\qquad
       \int_{-\beta_c}^{\beta_c}\sum_{i,j\in\mathbb Z}
              \Gamma_{h(t)}(e,(i,j,n))\,dt
                          =2m_+(n)\asymp g_n .
       \qquad}                                                      \tag{7}
$$
在 $|i|,|j|\le n$ 用逐图样下盖和 (5)，得 $n^2 a_e^*(n)\le C$。将此上盖代入刚才的远点界，$d>Ln$ 的总和至多
$$
             C g_n\sum_{d>Ln}d^{-1}(n/d)^p\le C L^{-p}g_n .
$$
取 $L$ 固定充分大，吸收尾部。其余项至多 $C_L n^2 a_e^*(n) g_n$，得到反向 $n^2 a_e^*(n)\ge c$。由逐图样两端比较和 (5) 得 (1)。最后对固定 $|i|\le Ln$ 在 (6) 中只求和 $j$，同样给 (2)。

## 在底壁两侧的高度

若 $v=(i,j,k)$，$1\le k\le r$，$|i|\le L k$，上述比较还给
$$
                   a_v^h(r)\asymp_L g_k(k/r)^2.                   \tag{8}
$$
确实在贴壁根取 $e_j$，用[两段相乘 (7)–(9)](../../../20261211-ising-c4-05/second.md)及 (1)，当 $r\ge32k$ 时得到
$\Gamma_h((0,j,k),(0,j,r))\asymp g_k g_r(k/r)^2$。水平位移 $O(k)$ 与倍率调整由清洁内点 Harnack 和逐图样振幅比较处理，$k$ 有界可沿有限路径。$r\le32k$ 直接用内区比较。由此可在两枚分离站各自到分界的水平距离不超过本身高度固定倍时，使用两份二次幂振幅的乘积估计。
