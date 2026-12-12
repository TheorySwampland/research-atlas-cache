# 移动交线穿过根时的接触项

沿用[斜半面 (1)–(4)、(9)](tilt.md)。以下计算属于同一组条件推导。令 $c=\pi/24$。积分变量 $d$ 是交线在条件面 $P$ 内到固定能量根的有号水平位移，$s$ 是从交线出发的斜半面上的长度。写
$$
     e=(\cos\theta,0,\sin\theta),\qquad
     n=(\sin\theta,0,-\cos\theta),\qquad 0<\theta<\pi .
$$
固定长度截断和固定高度截断依次记为
$$
 \begin{split}
     K_\theta^a(d)&=\int_a^\infty\int_\mathbb R
                 s A_{nn}(d+s\cos\theta,u,s\sin\theta)\,du\,ds,\\
     J_\theta^a(d)&=K_\theta^{a/\sin\theta}(d),\qquad a>0 .
 \end{split}                                                       \tag{1}
$$

## 结论

存在一份实偶分布 $B$，支在离零处的测试按 $B(d)=c/(2|d|)$ 计算。在 $\mathcal D'(\mathbb R)$ 中有
$$
 \boxed{\begin{aligned}
    K_\theta^a&=c\log(1/a)\,\delta_0+B
                              -c\log(\sin\theta)\,\delta_0+o(1),\\
    J_\theta^a&=c\log(1/a)\,\delta_0+B+o(1).
 \end{aligned}}                                                    \tag{2}
$$
余项对闭内角区间一致。对 $\phi_\lambda(d)=\phi(d/\lambda)$，
$$
        B(\phi_\lambda)=B(\phi)+c\log\lambda\,\phi(0).             \tag{3}
$$
因此把交线移过根时，即使斜面已与水平面成严格正角，仍存在对数接触。用同一高度而非同一斜面内距离截断，角度差额恰好抵消。

## 横截面表示

定义一维核
$$
      k_\theta(v)=\int_\mathbb R
           A_{nn}(v+\cos\theta,u,\sin\theta)\,du,\qquad
      l_\theta(v)=\int_\mathbb R
           A_{en}(v+\cos\theta,u,\sin\theta)\,du .
$$
在任一闭内角区间上，斜半面稿 (2) 的点态上盖给
$$
     |k_\theta(v)|+|l_\theta(v)|\le C(1+|v|)^{-3/2}.
$$
按 (3) 的横截面积分、旋转对称及负四次齐次性，
$$
 \begin{split}
     \int k_\theta(v)\,dv=c,\qquad
     \int l_\theta(v)\,dv=c\cot\theta,\qquad
     K_\theta^a(d)=\int_a^\infty s^{-2} k_\theta(d/s)\,ds .
 \end{split}                                                       \tag{4}
$$
例如第二式只余 $\cos\theta\sin\theta\int A_{11}(x,\sin\theta)d^2x$，$A_{33}$ 的面积积分为零，非对角分量亦然。

对固定 $\phi\in C_c^\infty(\mathbb R)$，有
$$
       K_\theta^a(\phi)=\int_a^\infty\frac{ds}{s}
                             \int k_\theta(v)\phi(sv)\,dv .
$$
在 $s<1$ 部分，减去 $c\phi(0)$ 后内积分的绝对值至多 $C_\phi s^\sigma$，任取 $0<\sigma<1/2$，用 $k_\theta$ 的 $\sigma$ 阶绝对矩。$s>1$ 时内积分为 $O_\phi(1/s)$。由此定义
$$
             B_\theta=\lim_{a\downarrow0}
                       (K_\theta^a-c\log(1/a)\delta_0)
$$
并有一致余项 $O_\phi(a^\sigma)$。令 $B=B_{\pi/2}$，由水平镜对称知它为偶。伸缩 $\phi$ 时将积分下限换为 $a/\lambda$，得 (3)。离根支撑的值由斜半面稿 (4) 给出。

## 角导数

仍按斜半面稿的转动场 $V$。在 $s$、$\theta$ 的极坐标中 $V=s n$，$n$ 指向角度减小方向。故将 $\operatorname{div}(AV)=0$ 沿交线积分，得到
$$
      \partial_\theta \int s A_{nn}\,du
                  =\partial_s\int s^2 A_{en}\,du .
$$
右边两项均在 (1) 的斜半面位置读取。先限 $s$ 的紧区间，再用斜半面稿的远端上盖去掉外截断，得
$$
      \partial_\theta K_\theta^a(d)=-a^{-1}l_\theta(d/a).
$$
也可在任意固定两角之间积分这一公式，以避免在无穷远先对角度微分。由 (4) 右边的分布极限为 $-c\cot\theta\,\delta_0$。在固定闭内角区间上按控制收敛沿角度积分，$B_\theta=B-c\log(\sin\theta)\delta_0$。用 (1) 的第二个截断则对数主项多出 $c\log(\sin\theta)\delta_0$，证得 (2)。

## 仅用这些守恒与边值不会矛盾

有显式三维张量通过以上所有数值检验。令 $X=(x,z)\in\mathbb R^3\setminus\{0\}$，在本节仅用 $X$ 表坐标。取
$$
      A_{ij}^{\rm ref}(X)
        =\frac1{48}(\delta_{ij}\Delta-\partial_i\partial_j)|X|^{-2}
        =\frac{\delta_{ij}}{12|X|^4}-\frac{X_iX_j}{6|X|^6}.
                                                                    \tag{5}
$$
它对称、守恒、完全正交协变，且比斜半面稿 (2) 的上盖更强。其 $33$ 分量的零高度分离值为 $1/(12|x|^4)$。在 $z>0$，$\int A^{\rm ref}_{33}(x,z)d^2x=0$，直接对水平 Laplace 积分。迹为 $1/(12|X|^4)$，面积积分 $\pi/(12 z^2)$，故两横向分量各为 $c/z^2$。这样 (1)–(4) 以及斜半面稿的转动计算全部适用。它还在三维有自然的齐次守恒分布延拓，直接对局部可积的 $|X|^{-2}$ 作 (5) 的分布导数即可。二维与一维的限制却各有相应的对数接触。

这个张量仅是对边值、守恒和面积约束的核验例，不是实际 Ising 切线。若要由三维延拓推出反证，仍需使用 (1) 之前的真实条件能量结构，或另给要求三维张量在过根超平面有良定义的限制的依据。三维中的齐次性和严格正夹角本身不足以提供该依据。
