# 零行与零反对角仍可有严格预解式余量

供[水平核反测](ultraviolet.md)使用。固定 $1<d<2$，取
$$
           d\mu(a)=(a^2-1)^{(d-3)/2}\,da,\qquad a>1 .
$$
在 $\mathcal H=L^2([L_0,\infty),\mu)$ 上取 $X=a-1$，$L_0>2$ 稍后取大，$e=1$。因 $d<2$ 而 $d>1$，$e$ 二次可积但不在能量型域。下文造非零对称型 $T$，使
$$
 \begin{gathered}
    |T[h,h]|\le C X[h],\quad
    T(e^{-ra},e^{-ra})=0,\qquad T(1,e^{-ra})=0,\\
          \int_0^\infty k^d T(e^{-kra},e^{-ksa})\,dk=0
                     \qquad(r,s>0),                                \tag{1}\\
   \boxed{\quad
    c(1+q)^{d-3}\le
           T[(X+q)^{-1}e,(X+q)^{-1}e]\le C(1+q)^{d-3}\qquad(q>0).
   \quad}                                                          \tag{2}
 \end{gathered}
$$
$T(1,e^{-ra})$ 直接按下面的核求和，不宣称常数有有限型值。并且 $B=X+\epsilon T$ 对充分小固定 $\epsilon>0$ 满足[压缩稿 (1)](compression.md)的严格余量条件。

## 单个能带

取非负非零 $g\in C_c^\infty((1,2))$，按 Lebesgue 测度定义核
$$
 \begin{aligned}
      F(u,v)&=\partial_u\partial_v(\partial_u-\partial_v)^2
                                                       [g(u)g(v)],\\
      H(u,v)&=-(u\partial_u+v\partial_v+1-d)F(u,v),\\
 T_L(h,j)&=L^{d-1}\iint H(u,v)\overline{h(Lu)}j(Lv)\,du\,dv .
 \end{aligned}                                                       \tag{3}
$$
$F$ 对任一变量的积分为零，对 $u+v$ 的任意函数配对也为零。径向 Euler 导数保持这两种消去。于是 $T_L$ 有 (1) 的两个指数等式。对 (1) 的 $k$ 积分，指数积分后只需 $H$ 与 $(ru+sv)^{-d-1}$ 配对。将 Euler 导数分部到此函数上恰好消去，给出零。

令 $f_t(u)=1/(u+t)$，$t>-1$。两次分部可写为
$$
 \begin{aligned}
     J(t)&=\iint F(u,v) f_t(u) f_t(v)\,du\,dv\\
      &=\iint g(u)g(v)\, z^2 w^2[6(z-w)^2+4zw]\,du\,dv,
             \qquad z=f_t(u),\quad w=f_t(v),\\
     M(t)&=\iint H(u,v) f_t(u) f_t(v)\,du\,dv
                       =(d-1)J(t)-tJ'(t).
 \end{aligned}                                                       \tag{4}
$$
第一行到第二行用 $f'=-f^2$ 等逐次微分。末行用 $u\partial_u f_t=-f_t-t\partial_t f_t$。因 $|z-w|=|u-v|zw$，$J$ 为严格正的递减函数。在 $t\ge0$ 有 $J(t)\asymp(1+t)^{-6}$，$|J'(t)|\le C(1+t)^{-7}$，故 $M(t)\asymp(1+t)^{-6}$。由连续性可先固定 $L_0$ 充分大，使该比较延伸到 $t\ge-1/L_0$。这一步实质上用了 $d>1$。

## 全部高能带

取 $T=\int_{L_0}^\infty T_L\,dL/L$。每段满足
$$
       |T_L[h,h]|\le C\int_{L}^{2L} (a-1)|h(a)|^2\,d\mu(a)
$$
且每点被覆盖的对数长度至多 $\log2$。对两个指数读数，(1) 的 $k$ 积分可逐段交换，因为取绝对值后每段至多 $C_{r,s} L^{-2}$。在 (2) 的第 $L$ 段，
$$
 T_L[(X+q)^{-1}e,(X+q)^{-1}e]
       =L^{d-3} M((q-1)/L)
                  \asymp L^{d-3}(1+q/L)^{-6}.
$$
按 $L$ 在 $q$ 两侧分段，$d-3<0$ 且 $d+3>0$，积分即为 (2)。常数允许依赖 $d,L_0$。取连续能带是为保留[反测稿](ultraviolet.md)中动量原点处的正则性。

## 从型的正号到真预解式序

写 $D_q=X+q$、$z=D_q^{-1}e$，$P$ 为到 $e^\perp$ 的投影。有
$$
                X[z]+q\|Pz\|^2\le C(1+q)^{d-3}.                   \tag{5}
$$
第一项只需按密度 $d\mu\asymp a^{d-3}da$ 积分。$q\le1$ 时第二项直接有界，$q>1$ 时用 $\|Pz\|\le\|z-e/q\|$，将
$\int (a-1)^2/[q(a-1+q)^2]\,d\mu(a)$ 在 $a=q$ 分开即可。

要比较 $D_q$ 与
$$
       (1-\eta)(X+\epsilon T)+q(I-\eta P)=D_q+R,\qquad
             R=(1-\eta)\epsilon T-\eta(X+qP).
$$
由型上盖，$Z=D_q^{-1/2}R D_q^{-1/2}$ 满足 $\|Z\|\le C(\epsilon+\eta)$。由 (2)、(5)，先令 $\eta=c_*\epsilon$，$c_*>0$ 足够小，得到
$$
         R[z]\ge c'\epsilon(1+q)^{d-3},\qquad
          \|D_q^{-1/2}Rz\|^2\le C\epsilon^2(1+q)^{d-3}.
$$
后式按型配对的对偶范数理解，对 $T,X,qP$ 各自用其绝对双线性型上盖，第二个槽取 $D_q$ 型范数一即可。用 $(I+Z)^{-1}=I-Z+Z(I+Z)^{-1}Z$，有
$$
 \langle e,D_q^{-1}e\rangle
      -\langle e,(D_q+R)^{-1}e\rangle
             \ge R[z]-2\|D_q^{-1/2}Rz\|^2>0
$$
对充分小固定 $\epsilon$ 和全部 $q>0$ 成立，证明[压缩稿 (1)](compression.md)。单能带的线性正号本身没有这种一致余量，使用全部高能带正是为了在 $q\to\infty$ 仍能控制二次误差。
