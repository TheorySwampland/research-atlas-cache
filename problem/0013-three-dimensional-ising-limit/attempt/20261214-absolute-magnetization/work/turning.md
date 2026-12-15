# 一个端盖同时读出相反的两次曲率变化

沿用[原格直扫](../../20261214-fixed-point-subtraction/work/sweep.md)的记号。$s(r)$ 为盘熵，$a$ 为 $s(r)/r$ 极限，$b(r)=s(r)-ar$。本页使用自旋迹平方根态，所有端均取完整格站矩阵，格胞平移和转角平均。$h(i\mid E)$ 是在根 $i$ 给定开集 $E$ 后加入该站的平均熵增，只对转角平均。$h(r)=s'(r)/(2\pi r)$ 为根切圆盘的熵增。以下先给格距一的精确式，传递时再让各半径同时放大。

## 改变圆环的端部

任取 $0<\lambda<1/16$，$l=\lambda r$。内圆与圆帽半径均取 $r$，分别以
$$
             O=(-l,r),\qquad C=(0,-r)
$$
为心。记 $d=|O-C|=\sqrt{l^2+4r^2}$，同心于 $O$ 的外圆半径 $B=r+d$。从内圆的最下点 $(-l,0)$ 沿直边走到 $(0,0)$，再沿圆帽
$$
          z_\theta=C+r(\sin\theta,\cos\theta),\qquad
          0\le\theta\le\theta_*=\pi-\arctan(l/(2r))
$$
走到外圆。两端都相切，直线和帽也相切。这条曲线称为前端。

在 $O$ 附近用从向下射线起逆时针的极角 $\varphi$，以 $\rho$ 表半径。前端是一张图 $\varphi=\psi(\rho)$，$r\le\rho\le B$。直边上的半径平方为 $r^2+(l-v)^2$，$v$ 是到帽顶的水平距离。帽上半径平方的导数为
$$
            2r(l\cos\theta+2r\sin\theta)>0
                                      \qquad(0\le\theta<\theta_*).
$$
各极角都在 $[0,\pi/4)$ 之内，因为帽所在盘的角半宽为 $\arcsin(r/d)$，中心方向为 $\arctan(l/(2r))$。后端取前端关于向下射线的反射。令
$$
       K(t)=\{r<\rho<B,\quad -\psi(\rho)<\varphi<t+\psi(\rho)\},
                  \qquad F(t)=\mathbf E S(K(t)).
$$
只取 $0<t\le3\pi/2$。此时整个端部和两侧的圆弧均相切接合，$K(t)$ 的边界没有尖口。两端按两处**相反方向**的图形定义，这对后面的局部化有用。

## 闭环

取 $A=\pi/2$，$U=K(A)$，$V$ 为其绕 $O$ 半转的像。余下两片为 $P,Q$。$U,V$ 正距，$P,Q$ 也正距。置
$$
       J=\mathbf E I(U:V)+\mathbf E I(D_r(O):D_B(O)^c)
                         -\mathbf E I(P:Q\mid UV).
$$
由纯性，整个环的熵等于 $s(r)+s(B)-\mathbf E I(D_r(O):D_B(O)^c)$。按 $U,V$ 分开计算也等于 $2F(3A)-2F(A)+\mathbf E I(U:V)-\mathbf E I(P:Q\mid UV)$。因此
$$
   b(r)+b(B)=2[F(3A)-F(A)]-a(r+B)+J .                               \tag{1}
$$
为了只在较短的环段上求导，固定 $h=\pi/8$，令
$$
    D_j=2F(jh)-F((j-1)h)-F((j+1)h),\qquad 4\le j<12 .
$$
各 $D_j$ 正是给定 $K((j-1)h)$ 后两端各接角长 $h$ 的条件互信息。两片正距。差分求和得
$$
 \boxed{\quad b(r)+b(B)=
    16\int_{3h}^{4h}\!\left[F'(t)-\frac{a(r+B)}{2\pi}\right]dt
       + J - 2\sum_{j=4}^{11}(12-j)D_j .\quad}                     \tag{2}
$$
沿[固定场切口恢复](../../20261214-fixed-point-subtraction/work/reverse.md)适用的格列，$J$ 及 $D_j$ 可逐项传递。分隔圈在每个已给定环段的内、外两道圆弧中部横穿，避开全部端盖。所需的四角并集均是有正距的分段光滑圆弧图的并，各端盖接合后的边界是普通图。这里只在**并好后的条件域**使用对偶。两端各自的新增部分可在内外圆处有相切的尖端，用内部片穷尽即可。若担心分隔圈的几何，可逐个 $j$ 固定并在剩余空带绕行，因 $3A+2\max\psi<2\pi$。

## 前端转动时的速度

把活动的前端转回原来位置，记该时的整段为 $\Omega_t$。用 $q_t(v)$ 和 $k_t(\theta)$ 分别记 $(-v,0)$ 与 $z_\theta$ 上给定 $\Omega_t$ 的有根熵增。绕 $O$ 单位角速度转动，外法向速度分别为
$$
                l-v,\qquad w(\theta)=l\cos\theta+2r\sin\theta .
$$
按格站首次进入作链式及面积换元，
$$
    F'(t)=\int_0^l(l-v)q_t(v)\,dv
                  +r\int_0^{\theta_*} w(\theta) k_t(\theta)\,d\theta .
                                                                    \tag{3}
$$
入站并列在平移平均下可略，等式按几乎处处读。$w(\theta)$ 非负且在外切点为零。
$$
           \int_0^{\theta_*}w(\theta)\,d\theta=2r+d=r+B .
$$
所以将整帽的熵增换成 $h(r)$、直边的熵增换成零，恰好留下
$$
        \frac{r+B}{2}[L(r)-i_{\rm lat}(2r)]
                    =\frac{r+B}{2\pi} b'(r)                        \tag{4}
$$
的周长外余项。

现在引入一只普通水平短圆头条 $T=D_r(C)+[-l,0]e_x$。在上直边距右切点 $v$ 处的熵增记为 $g_r(v)$，在右圆帽 $z_\theta$ 处的熵增写成 $h(r)-\delta_r(\theta)$，$0\le\theta\le\pi$。由对称性
$$
          g_r(l-v)=g_r(v),\qquad
                \delta_r(\pi-\theta)=\delta_r(\theta).
$$
两者均非负。前者用凸体在支撑半面内，根反演和纯性给非负。后者由圆盘在圆头条内及强次可加性给出。对 $3h\le t\le4h$，有
$$
       T\subset\Omega_t,\qquad
          T^-:=D_r(O)+[0,l]e_x\ \subset\ \Omega_t^c .
$$
第一式可以逐竖线或用极角看。$T$ 中每一盘的中心到 $O$ 的距离介于 $2r$ 与 $d$，故在环内。直边水平投影内的上边为零，正是前端的直边。右侧由同一个帽覆盖。其余点在前端后方，角下界至少 $-\arcsin(1/2)$。第二式中 $T^-$ 超出内盘的部分位于 $O$ 右侧，方向角至多 $\pi$，因 $t+\max\psi<\pi$ 不会遇到后端。沿前端所在的水平直边与右圆帽，$T^-$ 只接触直边，不侵入前端下方。故
$$
       -g_r(l-v)\le q_t(v)\le g_r(v),\qquad
          e_t(\theta):=h(r)-\delta_r(\theta)-k_t(\theta)\ge0 .      \tag{5}
$$


## 两个端点的一阶矩

设 $f_r(l)=\mathbf E S(T)$，并置
$$
       G=\int_0^{l/2}g_r(v)\,dv,\qquad
       D=r\int_0^{\pi/2}\delta_r(\theta)\,d\theta,\qquad
       M_\eta(r)=\int_0^{\eta r} v g_r(v)\,dv,\qquad 0<\eta\le\lambda/2.
$$
下标 $r$ 省掉了对 $l$ 的依赖。在求圆头条的宽度导数时**保持 $l$ 不变**。四个半直边和四个四分之一圆弧给
$$
   l(G-D)=\frac l4\partial_r\big|_l [f_r(l)-s(r)-al/\pi].             \tag{6}
$$
直边的右半部代入 $g$，左半部代入 $-g$，误差记为
$$
    E(t)=-\int_0^{l/2}(l-v)(g_r(v)-q_t(v))\,dv
                 +\int_{l/2}^l(l-v)(g_r(v)+q_t(v))\,dv .
$$
由 $g$ 的反射对称性，
$$
    \int_0^l(l-v)q_t(v)\,dv=lG-2M_{\lambda/2}(r)+E(t).               \tag{7}
$$
特别是靠左的一项再给出一个负的一阶矩。写
$$
    \omega(\theta)={\bf1}_{[0,\theta_*]}w(\theta)
                         -l{\bf1}_{[0,\pi/2]} .
$$
由 (3)–(7) 逐项相加，
$$
\begin{split}
    F'(t)-\frac{a(r+B)}{2\pi}+2M_{\lambda/2}(r)
       &=\frac{r+B}{2\pi}b'(r)+\frac l4\partial_r\big|_l
                                  [f_r(l)-s(r)-al/\pi]\\
       &\quad-r\int_0^\pi\omega(\theta)\delta_r(\theta)\,d\theta\\
       &\quad-r\int_0^{\theta_*} w(\theta)e_t(\theta)\,d\theta+E(t).
\end{split}                                                        \tag{8}
$$
记右边为 $Y(t)$。代回 (2) 即
$$
 \boxed{\quad b(r)+b(B)+4\pi M_\eta(r)=
   16\int_{3h}^{4h}\! Y(t)\,dt+J-2\sum_{j=4}^{11}(12-j)D_j
                         -4\pi\int_{\eta r}^{l/2} v g_r(v)\,dv .\quad} \tag{9}
$$
系数 $4\pi$ 与 $\lambda$、$\eta$ 无关。取 $\eta=\epsilon\lambda$ 也可。该式是任意固定短圆头条上的格恒等式，未经极限。$0\le\omega\le 2r\sin\theta$，在帽顶不留常数权。由普通向右延长的导数，
$$
       r\int_0^\pi\sin\theta\,\delta_r(\theta)\,d\theta
                 = L(r)-\partial_l F_r(l),\qquad
       F_r(l)=f_r(l)-s(r)-l p(2r).
$$
若在 $(r/N,l/N)$ 上用光滑紧支密度取平均，(6) 可对测度分部积分，只需传递 $F_r(l)-l i_{\rm lat}(2r)$ 的值。此步对 $L$ 无要求。(8) 中的角权和局部替换仍须分别处理。


## 直扫完全饱和时的角权

取[饱和列](../../20261214-fixed-point-subtraction/work/turn.md) $N\to\infty$，极限为 $Q$。给 $\rho=r/N$、$u=l/(\lambda_0 r)$ 分别以任意固定的光滑紧支概率密度取平均，$\rho$ 在正紧段，$1<u<2$，$0<2\lambda_0<1/16$。记此平均为 $\mathcal A$。记
$$
     V(t)=E(t)-r\int_0^{\theta_*} w(\theta)e_t(\theta)\,d\theta .
$$
由 (8) 有
$$
 \lim_{\lambda_0\downarrow0}\limsup_{N\to\infty}
      \left|\mathcal A\{Y(t)-V(t)\}\right|=0 .                      \tag{10}
$$
此差与 $t$ 无关。第一项由 $r b'(r)\to0$ 的局部一范数收敛。对 (6) 项以 $(r,l)$ 为变量分部积分，固定 $l$ 的 $r$ 导数落在密度上，只损失 $O(1/r)$。由
$$
        |f_r(l)-s(r)-al/\pi|
                           \le l[L(r)+i_{\rm lat}(2r)]
$$
得 $O(\lambda_0^2)$。最后角权项夹在零和
$$
                       2r[L(r)-\partial_l F_r(l)]
$$
之间。凹性允许以后面一段长度的割线作导数的下盖。由[全部直扫量的传递 (2)、(5)](../../20261214-fixed-point-subtraction/work/saturate.md)，取极限后再让 $\lambda_0\downarrow0$，该差的一范数趋零。也可直接用任意同步趋零的 $\lambda_0$，在任意子列上抽到几乎每个半径的斜率饱和，再用首斜率的一致可积性。

这里不曾把 $\omega-2r\sin\theta$ 估为 $O(\lambda r\sin\theta)$。在 $\theta>\theta_*$ 时此估计不成立。若只知正长度的割线饱和，无法从所写证明删去 $rL(r)$。一个精确分解是，记 $Z=L(r)-\partial_lF_r(l)$，
$$
\begin{split}
  R_\omega&=r\int_0^\pi(2r\sin\theta-\omega)\delta_r(\theta)\,d\theta,\\
  \frac{r+B}{2\pi}b'(r)-r\int_0^\pi\omega\,\delta_r\,d\theta
    &=2r[\partial_l F_r(l)-i_{\rm lat}(2r)]
                  +\frac{d-2r}{2\pi}\,b'(r)+R_\omega,\\
                  &\hspace{3em}0\le R_\omega\le 2r Z.               \tag{11}
\end{split}
$$
靠近 $\pi$ 的窄角可能在 $R_\omega$ 中有质量。

由 $b(B)-b(r)=o(1)$ 在上述倍率段上一致成立，(9)–(10) 给出一个充分条件。若 $\eta=\lambda/2$，在任意两条同一 $Q$ 的饱和列上比较 $\mathcal A[b(r)+2\pi M_\eta(r)]$，两列之差等于
$$
          8\,\Delta\mathcal A\int_{3h}^{4h}V(t)\,dt+o(1)             \tag{12}
$$
的迭代极限意义版本。$\Delta$ 指在同一参数分布下第一列减第二列，误差先取两列的上极限再送 $\lambda_0\downarrow0$。这里各 $J,D_j$ 的上盖可在 $\lambda_0$ 固定时统一，所需切口选在圆边的内段，因而可对各参数使用支配收敛。若 $\eta<\lambda/2$，还要在 (12) 右边加上
$$
                  -2\pi\Delta\mathcal A
                         \int_{\eta r}^{l/2}v g_r(v)\,dv .
$$
这一归约没有给 $V$ 的收敛，也没有把 $M_\eta$ 当作已知常数。尤其 (12) 只能用于满足整份直扫饱和的列。
