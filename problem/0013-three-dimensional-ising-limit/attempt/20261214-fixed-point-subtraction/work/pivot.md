# 圆头条直边的首矩抵消了直扫的短程损失

本页只在原格使用。记 $C=C_r[-l,0]$ 为[直扫稿](sweep.md)的圆头条，令
$$
 \begin{aligned}
   p_v&=(-v,r),\quad \bar p_v=(-v,-r),\quad 0<v<l,\\
   q_\theta&=(r\sin\theta,r\cos\theta),\quad
   \tilde q_\theta=(-l-r\sin\theta,r\cos\theta),\quad 0<\theta<\pi,\\
   g(v)&=h(C;p_v),\qquad \delta(\theta)=h(r)-h(C;q_\theta).
 \end{aligned}
$$
有根熵增与[透镜稿](lens.md)同义。$g$ 关于 $l/2$ 对称且非负，因圆头条含于根下半面，根反演及纯性给下盖。$\delta$ 关于 $\pi/2$ 对称且非负，由右端整盘的包含关系。令
$$
           M(r,l)=\int_0^{l/2} v g(v)\,dv .
$$
考虑加上 $2\pi M$ 的盘余项。一个原因是圆环的一头可以把直线分别接到两枚相反侧的圆上。按离右端点距离 $v$ 表示法向速度时，直边两半上给出一正一负两种 $g$，去掉无权积分后恰剩两次负的首矩。本页不预设该局部替换已被验证。

## 1　两根和移动

为在格上逐项求导，先给各格站的平面位置加相互独立的径向光滑扰动，支于半径 $\eta<1/10$ 的小盘内，自旋态及格站标号不动。仍作均匀格胞平移和转角。扰动后的熵及根增量加上同一隐含参数 $\eta$。用 $K_C(x,y)$ 表两枚不同根在给定 $C$ 内其余站后的条件互信息乘两点密度，逐有序对相加。更明确地，对有界测试 $\varphi$，
$$
   \int \varphi(x,y) K_C(x,y)\,dx\,dy
      =\mathbf E\sum_{i\ne j}
       \varphi(x_i,x_j)\, I(i:j\mid C\setminus\{i,j\}).
$$
右边的条件指实际所含标号。单点密度恒为一。$K_C$ 非负对称。固定有界参数段只涉及有限个标号，先给定格胞与角度，用各标号的独立光滑密度积分。因而在固定根 $x$ 处，条件区域按法向速度 $u(y)$ 移动时
$$
              \partial h(C;x)=-\int_{\partial C}
                                      u(y) K_C(x,y)\,d\ell_y .      \tag{1}
$$
这是对其余每个标号的入区概率作一次 Leibniz 微分，熵增的下降就是上述条件互信息。根本身随动时，先将整图作刚体运动使根不动。由旋转平均，$g,\delta$ 的对称性及$K$ 的反射对称性成立。对反射用原格沿格轴反射不变。以后第一变分仍按原格的 [Jacobian 证明](sweep.md)。

二根式的含义是先在受扰位置使用，再对一份或几份几何参数积分，最后送 $\eta\downarrow0$。平面片熵由格胞平移去掉边界事件，单根条件差在直边和圆弧上由转角平均去掉其它格站在边界的事件。即使某根位置与某段弧同心，按参数积分也可去掉固定格矢长的例外半径。直扫率用 $f'_{r,+}(0)-p(2r)$，或用有限长度的有根导数差，不要求二根核自己逐点有极限。

## 2　角向恒等式

写 $K$ 省略下标 $C$，$0<\theta<\pi/2$。将圆头条绕右帽圆心逆时针转，把沿帽顺时针走的根拉回原位。顶边的法向速度为 $-v$，底边为 $v$，左帽为 $-l\cos\phi$。故
$$
 -\delta'(\theta)=
       \int_0^l v[K(q_\theta,p_v)-K(q_\theta,\bar p_v)]\,dv
               +lr\int_0^\pi \cos\phi\,K(q_\theta,\tilde q_\phi)d\phi.
                                                                    \tag{2}
$$
令 $w(\theta)=1-\cos\theta$，$m(v)=\min(v,l-v)$。对 (2) 乘 $rw(\theta)$ 积分，负部移到右边，有
$$
 \begin{aligned}
   A&:=r\int_0^{\pi/2}w(\theta)\int_0^l
                                 m(v) K(p_v,q_\theta)\,dv\,d\theta\\
    &\le r\int_0^{\pi/2}\sin\theta\,\delta(\theta)d\theta
                          -r\delta(\pi/2)+E_1+E_2,\\
   E_1&=r\int_0^{\pi/2}w(\theta)
                    \int_0^l v K(q_\theta,\bar p_v)\,dv\,d\theta,\\
   E_2&=lr^2\int_0^{\pi/2} w(\theta)\int_{\pi/2}^\pi
                         |\cos\phi|K(q_\theta,\tilde q_\phi)d\phi\,d\theta .
 \end{aligned}                                                       \tag{3}
$$
这里 $A$ 已同时包括直边右半和左半对相应上半圆帽的两项。按右伸直臂的导数，
$$
  2r\int_0^{\pi/2}\sin\theta\,\delta(\theta)d\theta
               =f'_{r,+}(0)-f'_{r,+}(l)
               =L(r)-F'_{r,+}(l).                                  \tag{4}
$$
$F_r(l)=d_r(l,\infty)$，见[直扫 (3)](sweep.md)。所有公式在同一扰动版本中使用。式 (4) 左边的每枚根只放在前帽的一侧。

## 3　保持直边长度不变

对 $M$ 求半径偏导，先向下平移以固定顶边，两个圆心都相应下移。两枚圆帽的外扩速度均为 $1-\cos\theta$，下直边的速度为二。由 (1) 及左右对称性，
$$
 \begin{aligned}
          -\partial_r M\big|_l &= A+E_3+E_4,\\
    E_3&= r\int_{\pi/2}^\pi w(\theta)
                 \int_0^l m(v)K(p_v,q_\theta)\,dv\,d\theta,\\
    E_4&= 2\int_0^{l/2} v\int_0^l K(p_v,\bar p_u)\,du\,dv .
 \end{aligned}                                                       \tag{5}
$$
例如左帽项换 $v\mapsto l-v$ 给 $m$ 的左半。由 (3)–(5) 有
$$
 \boxed{\quad
  \partial_r\big|_l\,[b_{\rm disk}(r)+2\pi M(r,l)]
      \ge \pi[F'_{r,+}(l)-i_{\rm lat}(2r)]
                -2\pi\sum_{\nu=1}^4 E_\nu .
       \quad}                                                       \tag{6}
$$
这里可先只用 $s'_{\rm disk}-a$ 加 $2\pi\partial_r M$ 和 $f'_{r,+}(l)-a/\pi$，从而受扰位置时也不必识别新的面积率。系数没有常数倍损失。$l$ 越短，保留的 $F'_{r,+}(l)$ 越接近整条直扫率。

## 4　允许改变直边长度

若取 $l=\lambda r$，还要加 $2\pi\lambda\partial_l M$。有
$$
  \partial_l M\big|_r
      = \frac l4 g(l/2)
        -r\int_0^{l/2}v\int_0^\pi
                           \sin\phi\,K(p_v,\tilde q_\phi)d\phi\,dv .\tag{7}
$$
在 (3) 从 $v$ 换成 $m$ 时省下了
$$
  r\int_0^{l/2}(l-2v)\int_0^{\pi/2}
                    w(\phi)K(p_v,\tilde q_\phi)d\phi\,dv .
$$
这项可以用来补偿 (7) 的一部分，但 $w(\phi)/\sin\phi$ 在零点消失，故不能直接全部抵消。

**恢复点。** (6) 的四个 $E_\nu$ 都带跨侧几何。所涉两点的距离均至少为 $r$，例如 $E_2$ 的两份外法向夹角至少为直角，圆心横距 $l$ 只会增大横向分量。它们是格上的二根密度，不能直接由正距互信息的上盖控制同步变化的对角值。还须将 (7) 的负项接回。可先保持 $l$ 不变，或改用 $v\le\epsilon r$ 的首矩，$\epsilon\ll\lambda$。即使对每个固定窗得到小量，也还需使过渡段的端点值只由同一个饱和场给出。
