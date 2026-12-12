# 同一切线上的内外点比较

Lacia，ising-c2-08。采用[外点位移](shift.md)、[有限磁字表](gram.md)、[截锥内点](mirror.md)与[自选参数](walk.md)及其候选前提。真实抛物线 $Q$ 全程取磁场网的模差。下文给出 C 失败时，一整族有界参数上**同一枚切线**必须具有的严格符号。没有证明这些符号不可能同时发生。

## 选取单位距磁对

任取 $\lambda>0$，令
$$
       c=\frac{1+2\lambda}{1+\lambda},\qquad
       D=\tfrac12\log(1+2\lambda),\qquad
       r=\frac{\lambda}{1+2\lambda}.
$$
在右楔内取顶点 $(-1/\lambda,0,0)$、截于 $u=0$ 的未来截锥 $C$，模算子为 $\Delta_C$。取外点和内点
$$
       p'=(1,-c/8,0),\qquad p=(-1/(1+2\lambda),c/8,0) .
$$
两点类空距离一。写 $\psi_c=e^{-a-c b/8}\phi(0)\Omega$，定义
$$
       O_X(\lambda)=\langle\psi_c,e^{-\lambda Q}\psi_c\rangle,\qquad
       N_X(\lambda)=\|\Delta_C^{1/4}\phi(p)\Omega\|^2 .
$$
则
$$
 \boxed{\quad
   1\le O_X(\lambda)N_X(\lambda),\qquad
   \log N_X(\lambda)\le \mathbb E\log K_X(e^{Y_r-D}) .
         \quad}                                                     \tag{1}
$$
$Y_r$ 为[内点稿 (2)](mirror.md#读数与上盖)中的中心随机变量。第一式也是由[有限表 (1)](gram.md#有限表)得到的对偶估计，但此处只需 Cauchy 不等式。

确实，按[外点稿 (3)](gram.md#外点的连续泛函)，改用 $c/8$，$O_X$ 为 $\Delta_C^{-1/4}\phi(p')\Omega$ 的范数平方。和内点波配对时两指数抵消，给单位距二点一。可先在两侧分别取有余量的磁窗再撤去。内点处平移与推进到
$$
     u'=\frac{u+1/\lambda}{S},\qquad v'=S v,\qquad
     S=\frac{1+\lambda}{\lambda(1+2\lambda)} .
$$
于是截锥为[内点稿](mirror.md)的 $C_T$，$T=c$，$1-1/T=r$，$\theta=1/\lambda$，$\theta r=e^{-2D}$。得第二式。

## 同一枚切线上的必要条件

若 C 失败，则对**每个**固定的 $L<\infty,\ L>0$，都存在一枚非固定切线 $X$，满足
$$
  \boxed{\begin{aligned}
       O_X(\lambda)&>K_X(\sqrt{1+2\lambda})
                                  &&(0<\lambda\le L),\\
       I_X(s)&<1                     &&(0<s\le1),\\
       P_X(1,1/2)&>0 .
  \end{aligned}}                                                     \tag{2}
$$
$I_X$ 包括内点稿的整锥极限，$P_X$ 是 t16w 的双原函数。首行右边等于 $\langle\psi_c,e^{-c\lambda b/4}\psi_c\rangle$。这里调了磁点波的参数 $c$，保证用于两边比较的交叉磁距固定为一。由[有限字表](gram.md)的同一证明，对该 $X$ 在每个给定的 $\lambda$ 都能用一组截锥内奇磁字给严格违例。未要求同一有限表也对全部参数有效。

**证明。** 若没有这样的 $X$，每枚非固定切线都可选取[自选参数稿](walk.md)的两项之一，或某个 $0<\lambda\le L$ 使 $O_X(\lambda)\le K_X(e^D)$。最后一种选择由 (1) 对 $f_X(t)=\log K_X(e^t)$ 给
$$
       \mathbb E f_X(V_\lambda)\ge f_X(0),\qquad
       V_\lambda=
         \begin{cases}
            D&\text{概率 }1/2,\\
            Y_r-D&\text{概率 }1/2 .
         \end{cases}                                                \tag{3}
$$
均值为零。若磁二点为纯幂，则 (3) 取等而 (1) 的两式也都取等。内点稿 (3) 在 $\theta=1/\lambda$ 时的参考期望为 $(\theta r)^{-d}=e^{2dD}$。由[同稿的尾比较](mirror.md#纯幂下有限参数的等号)，真实读数达到参考值仍给全部阈值相等。$b$ 的 Gaussian 权仅从 $e^{-Tb/4}$ 换为 $e^{-q\theta b/4}$，仍处处严格正，故其余证明不变，整场固定。

在非纯幂情形，将 (3) 纳入[自选参数稿的次调和原理](walk.md#一个与参数无关的次调和原理)。核对所需的统一估计。$Y_r-D\le\log c-D\le0$，后一式来自 $(1+\lambda)^2\ge1+2\lambda$。正向超出量至多 $D_L=\tfrac12\log(1+2L)$。负向阈值 $s\ge D$ 时用 $Y_r$ 的负尾，在 $s<D$ 时再多付 $D_L+\log 2$ 即有统一平均超出量上盖，因为 $r<1/2$ 且 $Y_r\le\log 2$。对于远处的对数函数估计，概率至少 $c_0r$ 的事件 $-2<Y_r<-1$ 给 $-(2+D_L)<V_\lambda<-1$，而 $t>1+D_L$ 时 $\Pr(|V_\lambda|>t)\le C_L r e^{-t}$。这些就是该稿 (4)–(6) 的全部用途。负侧支撑含一条完整开半线，达到最大后也可由实解析唯一性延拓。因此同一有界弦误差与有界仿射差的刚性继续成立。端点回归原证给出矛盾。

此处对 $L$ 的依赖发生在超出量上盖及远处对数函数的半径。不能直接把 $L=\infty$ 代入 (2)。
