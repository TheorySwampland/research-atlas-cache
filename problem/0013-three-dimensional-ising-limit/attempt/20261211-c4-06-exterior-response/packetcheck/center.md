# 无穷回归测度上的两个谱密度

Lacia，ising-06。采用 02 [两动量稿的有理谱平衡](../../20261211-ising-c4-02-entropy/infinite/kernel.md#纯剪切的质量参照)、08 [真长度中心表示](../../20261211-ising-c4-08-even-spectrum/residue/center.md#迹列和有限长度带)、[标量右逆 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)和各自上游候选。本页在物理中心上用一个固定的 Gaussian 平均。由此有理谱的扣除可以用于任意带一次对数矩的可积质量窗。真长度上的指数波系数可以用同一个平均扣除。下篇[剪切的正定核](hardy.md)用两处余量相消来计算真实的未截断内积。

## 两种偏振

取非固定集 $S$ 上的不变 Radon 测度 $m$，允许 $m(S)=\infty$，假定 $\int b\,dm=1$、$\int\sqrt b\,dm<\infty$ 及 $\int\dot a\,dm=0$。这里 $b(X)$ 是迹二点，$a(X)=\|\Lambda Z_1\|_X^2$。一点表示沿尺度流 $\sigma_t$ 的导数。写一份真剪切谱为 $dD_X(M)$，于是
$$
  D_{\sigma_t X}[g]=e^t D_X[g(e^t\,\cdot\,)],\qquad
  D_X[(1+M^2)^{-1}]=2a,\qquad D_X[(1+M^2)^{-2}]=a+\dot a .
$$
有 $D_X([0,L])\le C L$，$\dot a\in L^1(m)$。记 $\mathscr X_p=L^p(S,dm;\mathcal K_{+,X})$。在真长度 $\Lambda=\lambda>0$ 上 $\mathscr X_2=L^2(d\lambda;\mathcal N)$，$Z=\sigma d/\lambda$，$\sigma=\sqrt{\pi/2}$，$d=-u_\ell(1)/2$。物理中心乘子 $h(X)$ 在此处作用为 $\beta(h\circ\sigma_{-\log\lambda})$。

令 $V_t=J_t\mathcal C$、$V_w=J_w\mathcal S$，$\mathcal C,\mathcal S$ 是从 $r>0$ 到 $M>0$ 的余弦与正弦变换，系数 $1/\sigma$。两个 $V_j$ 都先在单枚切线上使用，$j=t,w$。取 $e_p(r)=e^{-pr}$，$p>0$，则
$$
 \begin{aligned}
   V_t e_p&=(v_p+v_{-p})/(2\sigma p),&
   V_w e_p&=(v_{-p}-v_p)/(2\sigma p).
 \end{aligned}
$$
其中 $v_p$ 如[剪切波](angular.md#结论)。由右逆稿，令 $\epsilon_t=1,\ \epsilon_w=0$，两行同写成
$$
 \begin{aligned}
    V_j e_p(\lambda)&=e^{-p\lambda}b_j+R_j(p\lambda),\\
     R_j(\lambda)&=\epsilon_j c(\lambda)d+h_j(\lambda),&
      c(\lambda)&=\frac{1-(1+\lambda)e^{-\lambda}}{\lambda}.
 \end{aligned}                                                       \tag{1}
$$
具体 $b_t,b_w$ 是右逆稿 $b_*$ 和横反射像按上面两行的和、差再除 $2\sigma$，$h_j$ 用该稿 $h$ 作同一运算。于是
$$
   \int_0^\infty e^{-\lambda} h_j(\lambda)d\lambda=0,\qquad
   e^{-\lambda}b_j\in\mathscr X_\infty,\qquad
            R_j,h_j\in\mathscr X_1\cap\mathscr X_2\cap\mathscr X_\infty .
$$
这里 $b_j$ 是由紧支角中心窗 $\beta(f)$ 局部化以后相容的角向量。以下不要求它自身有有限角范数。写
$$
   \Delta_j=2\|R_j\|_2^2+
       4\Re\int_S\langle (e^{-\lambda}b_j)_X,(R_j)_X\rangle_Xdm .
                                                                    \tag{2}
$$
交叉项绝对可积。特别 $\Delta_w=2\|h_w\|_2^2$，因为先对 $b_w$ 作角中心截断用正交式，再去截断。在每个物理中心内这些角窗和 $\Lambda$ 对易，且作用在 $e^{-\lambda}b_w$ 后有同一 $\mathscr X_\infty$ 上盖，故可用 $\mathscr X_1$ 对偶。具体可在有限物理中心窗内用强收敛，再由可积上盖去窗。

## 公共的中心窗

在 $S$ 上任选 $0\le f_n\le1$ 连续紧支，递增至一。取
$$
   \phi(t)=\pi^{-1/2}e^{-t^2},\qquad
   w_n(X)=\int_{\mathbb R}\phi(t) f_n(\sigma_t X)\,dt,\qquad
   D_n=\frac4\pi\int_S f_n a\,dm .
$$
于是 $w_n\in L^1(m)$、$0\le w_n\uparrow1$。$D_n$ 只用未磨光的 $f_n$。有如下密度式，误差在各自开半轴逐点趋零，且对 $n$ 一致满足
$$
 \boxed{\begin{aligned}
      \int_S w_n(X)\,dD_X(M)dm(X)
               &=\big(D_n+e_n(M)\big)dM,&
         |e_n(M)|&\le C(1+|\log M|),\\
      \langle b_j,\beta(w_n\circ\sigma_{-\log\lambda})b_j\rangle
               &=D_n-\Delta_j+e_{n,j}(\lambda),&
         |e_{n,j}(\lambda)|&\le C(1+|\log\lambda|).
 \end{aligned}}                                                       \tag{3}
$$
第二行用正窗的单调极限。两行的逐点读数取下文给出的连续代表即可。相应地，对 $g\in L^1((1+|\log M|)dM)$ 及 $F\in L^2((1+|\log\lambda|)d\lambda)$，
$$
 \begin{aligned}
     \int_S w_n D_X[g]dm
          &=D_n\int g(M)dM+o(1),\\
     \int_S w_n\|(F(\lambda)b_j)_X\|_X^2dm
          &=(D_n-\Delta_j)\int|F(\lambda)|^2d\lambda+o(1).
 \end{aligned}                                                       \tag{4}
$$
可用极化取两个不同输入。特别 $g$ 不必光滑，也不要求有理近似的一致误差乘 $D_n$ 仍小。

## 对数轴上的还原

这里用卷积 $k*z(t)=\int k(t-u)dz(u)$，Fourier 变换核为 $e^{-i\xi t}$。对每个 $n$ 设 $z_n$ 为平移有界的测度，允许界依赖 $n$。若 $k$ 是积分为一的 Schwartz 函数，$\widehat\phi/\widehat k$ 也是 Schwartz 函数，而常数 $d_n$ 满足
$$
       (k*z_n)(t)-d_n\to0,\qquad
         |(k*z_n)(t)-d_n|\le C(1+|t|),
$$
则 $\phi*z_n$ 满足同一结论。确实以 $\psi$ 表比值的逆变换，$\int\psi=1$，$\phi*z_n=\psi*(k*z_n)$，按 $|\psi(u)|(1+|u|)$ 的可积性即可传递。只在此步对已选的核作除法。

由平衡条件，对
$$
         A_n(t)=\frac4\pi\int_S f_n(X)a(\sigma_t X)dm
$$
有 $A_n(t)-D_n\to0$ 及 $|A_n(t)-D_n|\le(4/\pi)|t|\|\dot a\|_1$。事实上 $A_n'(t)$ 的积分将 $a$ 换成 $\dot a$，按不变性和支配收敛逐点趋零，且有共同上盖。

对第一行取 $z_n$ 为 $M^{-1}\int f_n dD_X dm$ 在 $u=\log M$ 下的推前。平移有界由 $D_X([0,L])\le CL$。有
$$
       (k*z_n)(t)=A_n(-t),\qquad
       k(t)=\frac{1}{\pi\cosh t},\qquad
       \widehat k(\xi)=\frac1{\cosh(\pi\xi/2)} .
$$
由换单位，$f_n$ 换为 $w_n$ 对应将 $z_n$ 与 $\phi$ 卷积。比值为 $e^{-\xi^2/4}\cosh(\pi\xi/2)$，故得 (3) 第一行。由对数坐标回到 $dM$ 时 $M^{-1}$ 刚好消去。

对第二行，固定 $j$，取 $z_n=C_n(t)dt$，其中
$$
          C_n(t)=
              \langle b_j,\beta(f_n\circ\sigma_{-t})b_j\rangle .
$$
这是非负局部连续函数。每段 $t$ 所用的角中心支撑都含在一枚紧集内，故可用局部向量和中心窗的一致连续性。平移有界来自
$$
   \int_0^{\log2} C_n(t+x)dx
       \le C\int_S f_n(\sigma_{-t}X)
                         \|(\mathbf1_{[1,2]}(\Lambda)b_j)_X\|_X^2 dm
       \le C\|f_n\|_{L^1(m)} .
$$
这里 $x=\log\lambda$，$b_j$ 乘局部长度窗后在 $\mathscr X_\infty$，由 (1) 得到。取
$$
        k(t)=2e^{-t}e^{-2e^{-t}},\qquad
        \widehat k(\xi)=2^{-i\xi}\Gamma(1+i\xi).
$$
则
$$
   (k*z_n)(t)
       =2\int_S f_n(\sigma_{-t}X)
                             \|(e^{-\lambda}b_j)_X\|_X^2 dm .
$$
由 (1)–(2)，将此处的 $e^{-\lambda}b_j$ 换成 $V_j e_1$，右边增加一项一致有界且逐点趋于 $\Delta_j$ 的数。另一方面
$$
     2\|V_j e_1\|_X^2
       =\frac4\pi
         \begin{cases}
            a+\dot a,&j=t,\\
            a-\dot a,&j=w .
         \end{cases}
$$
故 $(k*z_n)(t)-(D_n-\Delta_j)$ 逐点趋零，模至多 $C(1+|t|)$。此时 $\widehat\phi/\widehat k$ 仍为 Schwartz 函数，由 Gamma 函数在竖带的估计及固定小圆求导即可。应用还原步骤得 (3) 第二行，因为 $w_n$ 对应的正读数正是 $\phi*z_n$。这一步可先将定义 $w_n$ 的 $t$ 积分限在紧段，再作单调收敛。最后 (4) 由 (3) 与支配收敛得到。

**使用边界。** 可以在任何有限个质量和长度输入上同时使用同一列 $w_n$。(3) 的误差趋零不含对变化输入的统一速率。两份发散的正量均在同一个中心窗内计算，不将其各自极限相减。
