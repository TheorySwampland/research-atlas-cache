# 从余弦差到对偶高斯波的振子余项

ising-max-03，Lacia。固定题定三维最近邻临界自由态的任一实际磁切线 $X$。采用本端[余弦判据 (1)–(5)](neumann.md)、02 [全偶首项 (1)][even]、[两份振子读数 (3)][dual]、[内部型 (3)][form] 以及 t16w [指数传递 (4)–(5)][transfer]及各自候选上游。后四稿 Git blob 为 `03f8b99bb647`、`ac944352f902`、`117ab71c6d9a`、`0c0211fcecc1`。这里 $U=J_c1,\ \zeta$ 是全偶首项的相容对偶代表。设
$$
 \begin{gathered}
     H=M^2,\quad Q=\Lambda^2,\qquad
     \mathfrak h_s=\tfrac12(s^{-2}H+s^2 Q),\qquad
     V_s=\sqrt s\,e^{-s^2 Q/2}\zeta,\\
     B_s=\|V_s\|^2,\qquad
     R_s=(\mathfrak h_s-\tfrac12)V_s,\qquad
     d_X(s)=\|(\mathfrak h_s+1)^{-1/2}R_s\|^2 .
 \end{gathered}
$$
$d_X(s)$ 只在本页和[振子谱稿](below.md)表非负余项，与双频率稿 $d_X$ 的接触读数不同。$R_s$ 在振子型域的反对偶中使用。$B_s\asymp1$，$\|\mathfrak h_s^{1/2}V_s\|\le C$，由余弦稿 (4) 及长度环估计。

## 双向不等式

取 $0<\eta<1/2$ 不超过全偶首项所许，作 $s>0$ 上的可积权
$$
         k(s)=
         \begin{cases}
            s^{-3/2}e^{-1/(4s^2)},&0<s<1,\\
            s^{-1-\eta},&s\ge1 .
         \end{cases}
$$
则
$$
 \boxed{\quad
       d_X(1)\le C\Delta_X^+(1),\qquad
       \sqrt{\Delta_X^+(1)}
                 \le C\int_0^\infty k(s)\sqrt{d_X(s)}\,ds .
 \quad}                                                             \tag{1}
$$
注意第一式是单一尺度，反向须平均倍率。以下不先假设振子在半阶有下盖。定义
$$
        F=(H+1)e^{-\Lambda}\zeta,\qquad
        \mathcal V=\operatorname{Dom}M,\quad
        \|v\|_{\mathcal V}=\|(1+H)^{1/2}v\|.
$$
余弦稿 (1) 和 $(H+1)C_1=U$ 给
$$
 \boxed{\qquad
   \Delta_X^+(1)
         =\|F-U/a_c(1)\|_{\mathcal V^*}^2
         =\sup_{\|w\|_{\mathcal V}\le1,\ \langle U,w\rangle=0}
                                    |\langle w,F\rangle|^2 .
 \qquad}                                                           \tag{2}
$$
最后一个正交投影用 $\langle C_1,F\rangle=1$，$\langle U,C_1\rangle=a_c(1)$。正交约束会消去参数无穷端的边界项。

## 高斯源与指数源

在 $\mathcal V^*$ 中有
$$
  \boxed{\qquad
       R_s=\frac{\sqrt s}{2}\,\Lambda e^{\Lambda-s^2Q/2} F,\qquad
       R_{\sqrt2 s}=2^{1/4}e^{-s^2 Q/2}R_s .
  \qquad}                                                          \tag{3}
$$
说明含长度零端的证明。对 $f=e^{-\lambda}$ 的函数演算用链式
$$
 [H,\phi(f)]=\phi'(f)[H,f]-\phi''(f)f^2
$$
按型读取，来自 $[f,[H,f]]=2 f^2$，零长度按 02 无原子候选去掉。先对多项式，再以 $C^3[0,1]$ 逼近，型连续性用有界长度乘子的图代价。取 $\phi(e^{-\lambda})=e^{-s^2\lambda^2/2}$，在 $f=0$ 端平滑，$\phi'(f)=s^2\lambda e^{\lambda-s^2\lambda^2/2}$。二阶导数满足
$$
          \phi''(f) f^2=(s^4\lambda^2-s^2)\phi(f)-f\phi'(f).
$$
于是对 $v\in\mathcal V$，
$$
       (H+s^4 Q-s^2)\phi(f)v
        =\phi'(f)(H+1)f v+(\phi(f)-f\phi'(f))Hv .
$$
代入余弦稿的 $v=C_b/a_c(b)$ 再送 $b\downarrow0$。$Hv\to0$ 于 $\mathcal V^*$，左边及右侧第一份由余弦稿 (3)–(4) 的局部图收敛和指数尾传递。乘 $\sqrt{s}/(2s^2)$ 即得 (3)。因此 $s=1$ 时可把 $F$ 换为 $F-U/a_c(1)$，因为 $\Lambda e^{\Lambda-Q/2}$ 乘 $U$ 为零。该乘子在 $\mathcal V$ 有界，且 $\mathfrak h_1+1\ge (H+1)/2$，得到 (1) 首式。

## 零系数测试的严格余量

若 $\langle U,w\rangle=0$，则对 $0<l\le1$ 有
$$
       \|\mathbf1_{\Lambda\le l}w\|
                       \le C l^{1/2+\eta}\|w\|_{\mathcal V}.        \tag{4}
$$
这是全偶首项的伴随求和。具体在 $M\le1$ 与 $1\le u\le1/l$ 的二幂质量带分别扣掉局部 $\zeta$ 乘该带 $\langle U,w\rangle$，余量由 $C l^{1/2+\eta}$ 与 $C(ul)^{1/2+\eta}/u$ 乘 $\|w\|_{\mathcal V}$ 上盖。最后 $M>1/l$ 的原波及扣项均至多 $Cl\|w\|_{\mathcal V}$，因为 $\|1_{M>1/l}M^{-1}U\|\le C\sqrt l$。全部扣项和为零。故若 $\|w\|_{\mathcal V}\le1$，则
$$
 \begin{aligned}
   \|(\mathfrak h_s+1)^{1/2} e^{-s^2Q/2}w\|
         &\le C\begin{cases}s^{-1},&s<1,\\s^{-1/2-\eta},&s\ge1,\end{cases}\\
   |\langle w,V_{\sqrt2 s}\rangle|&\le C s^{-1/2-\eta}
                                                   \qquad(s\ge1).
 \end{aligned}                                                      \tag{5}
$$
普通及势项取 (4) 后按长度环求和。质量项用实有界乘子 $g$ 的
$\|M(g w)\|\le C(\|g\|_\infty\|Mw\|+\|g'(\Lambda)w\|)$，对高斯也可将 $g$ 与 $\sqrt{2-g^2}$ 的局部化式相加。外面还有 $s^{-1}$，故导数项至多增加有界次的 $s\Lambda$。第二行用同一长度段分割及 $\|L_l\zeta\|\le C\sqrt l$。

## 撤去高斯

写 $a(s)=\exp(-1/(4s^2))$。普通标量积分给
$$
   e^{-\Lambda}\zeta=
       \frac{1}{2^{1/4}\sqrt\pi}\int_0^\infty s^{-5/2}a(s)V_{\sqrt2 s}\,ds .
$$
在 $\mathcal V$ 中亦绝对收敛，因各波普通范数一致，质量图至多 $C(1+s)$。由 $2s^3\partial_s V_{\sqrt2 s}=(s^2-4s^4 Q)V_{\sqrt2 s}$ 得到
$$
 \begin{split}
   s^{-5/2}a(s)(H+1)V_{\sqrt2 s}
      &=4s^{-1/2}a(s)R_{\sqrt2 s}
              +\partial_s\big(2s^{1/2}a(s)V_{\sqrt2 s}\big).
 \end{split}
$$
先在正紧参数段配满足 (5) 的 $w$。原点的指数和无穷端的 $s^{-\eta}$ 都使边界项消失。由 (3)，
$$
      \boxed{\quad
       \langle w,F\rangle
           =\frac4{\sqrt\pi}\int_0^\infty
             s^{-1/2} a(s)\langle e^{-s^2Q/2} w,R_s\rangle ds .
      \quad}                                                       \tag{6}
$$
$\mathfrak h_s$ 型域内用 (5)，得到绝对积分及 (1) 第二式。这里没有把一个正长度的分布等式擅自延至零点，(2) 的零系数测试正是所需条件。

[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[dual]: ../../20261211-ising-c4-02-entropy/beam/dual.md
[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
[transfer]: ../../20261211-conformal-locality/ray/transfer.md
