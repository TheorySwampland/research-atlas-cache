# 三阶矩的提升

本页证明[二阶域 (3)](trace.md)。只用该页的 (2)、[循环压缩 (1)–(2)](cyclic.md)、[三半阶变换的收缩 (3)](lift.md)与[全输出范数 (2)](../norm.md)的逐质量等式。设 $d\ne0$，令 $\rho(dy)=\langle d_0,\nu(dy)d_0\rangle$，$\sigma_0=\sqrt{\pi/2}$。横向反射给 $\rho$ 偶。结论为
$$
          \boxed{\quad
     \int |y|^{2.53}\rho(dy)<\infty
                       \quad\Longrightarrow\quad
     \int |y|^3\rho(dy)<\infty .\quad}                              \tag{1}
$$
特别若采用 [helicity 联合谱](../helicity/joint.md)的前提及[狭缝幂界 (1)](../helicity/slit.md)，(1) 左端可得，因此联合谱情形必有第三绝对矩。下文不要求 $d$ 的自旋半阶正则性。

## 两个分量的变换

记 $x=|y|$，在 [lift](lift.md) 的条件测度空间 $\mathcal L$ 上，$\mathbb E_\omega$ 指条件于 $\omega$ 的平均，$\mathbb E$ 指全部平均。置
$$
 \begin{gathered}
   A(u)=\frac{u}{2}\log\frac{1+u}{|1-u|},\qquad
   B(u)=\frac{\pi u}{2}\,\mathbf1_{\{u<1\}},\\
   K(M,y)=y\big(A(M/x)-1\big)+i x B(M/x),\quad K(M,0)=0,\\
   \Pi h=h-\mathbb E_\omega h-y\mathbb E[y h] .
 \end{gathered}                                                       \tag{2}
$$
$\Pi$ 是正交投影，因条件下的 $1,y$ 标准正交。$\Pi$ 只去掉整份条件常数及全局一个 $y$ 方向。令 $J_d=d_0\mathcal H$，$P=J_dJ_d^*$，$F=(I-P)N/\|d\|$ 如[循环压缩](cyclic.md)。则
$$
 \boxed{\quad
  \frac{M^2 J_d^*N(M)}{\|d\|}=\mathbb E[x^2 A(M/x)],\qquad
       M^2(\mathcal H T F)(M)=\Pi K(M,\,\cdot\,).\quad}              \tag{3}
$$
第一式在 $x=0$ 取零。两式按正质量开轴的分布，亦可在下文的加权空间读。

第一式是 [helicity 半阶角稿 (3)](../helicity/spin.md)。为核实第二式，以 $F=\sigma_0(\phi-\Phi)/\lambda$ 在 $\mathcal N_0$ 中表示，$\phi=\mathbb E e^{i\lambda y},\ \Phi=\mathbb E_\omega e^{i\lambda y}$。按 [lift (1)](lift.md)，有
$$
                 TF=\Pi\left[\sigma_0\frac{1-e^{i\lambda y}}{\lambda y}\right].
                                                                    \tag{4}
$$
$y=0$ 用极限。确实 $yF$ 是括号内的条件 $y$ 系数减去全局 $y$ 系数再乘 $y$。梯度部分由 $\nabla F=-i\sigma_0\Pi_\omega^\perp e^{i\lambda y}$ 在 $v\lambda$ 上积分得到，正好是余下部分。该梯度公式已由[循环压缩 (4)](cyclic.md)前的截断证明，局部积分可按强积分作，因梯度模一致有界。$F\in\operatorname{Dom}\sqrt H$ 由该页两端截断成立。

对 $x>0$，将三半阶变换作用在 $\sigma_0(1-\cos(\lambda x))/\lambda$ 上，结果为 $x^2 A(M/x)/M^2$。这是用核 $\sin(M\lambda)/(M\lambda)-\cos(M\lambda)$ 作一次分部积分，见上述半阶角稿。另有
$$
     \mathcal H[\sigma_0\sin(\lambda x)/(\lambda x)]\!(M)
                   =\frac{\pi}{2M}\mathbf1_{\{M>x\}},\qquad
     \mathcal H[\sigma_0]\!(M)=\frac{\pi}{2M} .
$$
在正质量开轴上第一式可先用指数阻尼；正弦乘积除以 $M x\lambda^2$ 的积分为 $\pi/(2\max(M,x))$，余弦乘正弦除以 $x\lambda$ 的积分为 $\pi\mathbf1_{\{x>M\}}/(2x)$。常数公式也可在测试上取 $x\downarrow0$。在 (4) 中扣去条件常数 $-i\sigma_0$ 后，虚部给 $i x B(M/x)/M^2$。实部给 $y A(M/x)/M^2$，再扣全局 $y/M^2$ 不改投影。得 (3)。用正质量紧支光滑波配对，长度侧测试在零端 $O(\lambda^2)$、大端迅降，括号内的函数一致有界。故逐 $y$ 的分布计算与 $\Pi$ 相容，右端的局部二次可积也由下文 (6) 的 $m=2.53$ 可见。这里 $TF$ 无需预设普通长度平方可积。

## 上界与下界

固定 $2.53\le m\le3$，只用这一区间内统一的常数。记
$$
 \begin{aligned}
  U(m)&=2\int_0^\infty u^{m-3}(1-A(u))du,\\
  L(m)&=\int_0^\infty u^{m-3}((A(u)-1)^2+B(u)^2)du .
 \end{aligned}
$$
上端 $A-1=O(u^{-2})$，零端有界，$u=1$ 只有对数奇性。故两式绝对收敛而连续，且
$$
                  \boxed{\qquad L(m)-U(m)>0.03 .\qquad}             \tag{5}
$$
差的被积函数去幂权后是 $A^2+B^2-1$。在 $u<1$ 用 $A=u^2+u^4/3+u^6/5+\cdots$，在 $u>1$ 用 $A=1+u^{-2}/3+u^{-4}/5+\cdots$，取部分平方系数得下界
$$
 \begin{aligned}
   &\frac{\pi^2}{4m}-\frac1{m-2}
        +\frac1{m+2}+\frac{2}{3(m+4)}+\frac{23}{45(m+6)}
        +\frac{2}{3(4-m)}+\frac{23}{45(6-m)} .
 \end{aligned}
$$
首两项之和递增，在 $2.53$ 处大于 $-0.913$。其余五项之和至少
$1/5+2/21+23/405+2/(3\cdot1.47)+23/(45\cdot3.47)>0.952$。即得 (5)。

假定 (1) 左端成立。取 $0<\epsilon\le0.02$，$m-\epsilon\ge2.53$，且已知 $\mathbb E x^{m-\epsilon}<\infty$。取 $R\ge1$ 并置
$$
          w(M)=\frac{M^{m-3}}{1+(M/R)^\epsilon},\qquad
          J_R=\mathbb E\left[\frac{x^m}{1+(x/R)^\epsilon}\right].
$$
由换元 $M=xu$，
$$
 \begin{aligned}
 \int w(M)\|K(M,\cdot)\|_{\mathcal L}^2dM
                      &\ge (L(m)-o(1))J_R,\\
 2\int w(M)\,\mathbb E[x^2(1-A(M/x))]dM
                      &\le (U(m)+o(1))J_R .                         \tag{6}
 \end{aligned}
$$
$o(1)$ 随 $\epsilon\downarrow0$ 趋零，一致于 $m,R$。因为比值 $(1+(x/R)^\epsilon)/(1+(xu/R)^\epsilon)$ 在 $1$ 与 $u^{-\epsilon}$ 之间，用上面所述被积上盖及 $|1-u^{-\epsilon}|$ 作支配收敛即得。绝对值的同类上盖也给两式的绝对收敛。只取 $w=M^{2.53-3}$ 时同一计算精确给 $L(2.53)\mathbb E x^{2.53}$ 与 $U(2.53)\mathbb E x^{2.53}$。

被 $\Pi$ 去掉的部分在加权范数下只有一致有界的代价，
$$
            \int w(M)\|(I-\Pi)K(M,\cdot)\|^2dM\le C .              \tag{7}
$$
具体地，逐个 $y$ 在 $M^{m-3}dM$ 的范数为 $\sqrt{L(m)}\,x^{m/2}$。故由 Minkowski，条件常数的代价按范数至多 $C\mathbb E_\omega x^{m/2}\le C$，全局 $y$ 系数的代价至多 $C\mathbb E x^{1+m/2}\le C'$，只需 (1) 左端。

对右侧的物理质量范数，令 $b(M)=\mathbb E[x^2 A(M/x)]$。由[二阶域 (2)](trace.md)及 $P$ 约化，
$$
  \frac{J_d^*V}{\|d\|}=(1+M^2)^{-2},\qquad
  \frac{J_d^*Y}{2\|d\|}=\frac{M^2(M^2+5)}{(1+M^2)^3}.
$$
后式由 $\sigma_0\lambda(1+\lambda)e^{-\lambda}/2$ 的三半阶变换，也是 [helicity 二阶域 (2)](../helicity/domain.md) 的计算。$V\in\operatorname{Dom}\mathsf M^2$ 直接由两枚有理质量波，且 $(I-P)Y$ 亦在此域。于是对任意固定 $\theta>0$，
$$
 \begin{aligned}
    \|\mathsf M^2\sqrt{w(\mathsf M)}F\|^2
     &\le (1+\theta)\int 2w(M)(1-b(M))dM+C_\theta .                \tag{8}
 \end{aligned}
$$
先在有界正质量带上对 $F=(I-P)(N-V+V)/\|d\|$ 使用带 $\theta$ 的平方和上盖。用逐质量范数等式将 $(I-P)(N-V)$ 的模方换成 $\|Y/2\|^2-\|P(N-V)\|^2$ 的相应谱密度。$Y$ 的 $P$ 部分乘 $M^2/(2\|d\|)$ 后模方是 $1+O(M^{-2})$ 于大端，小端有界。$P(N-V)$ 以 $M^2/\|d\|$ 乘后，负模方用 $-s^2\le1-2s$，$s=b(M)-M^2/(1+M^2)^2$。余项和两个已知二阶域代价均有一致可积上盖，因为 $w\le M^{m-3}$。按 (6) 的绝对收敛去带即得 (8)。同法也给单一幂权 $w=M^{m-\epsilon-3}$ 时的有限性。

## 迭代

由 (8) 的单幂版本和 [lift (3)](lift.md) 最后一条及其单幂版，$F$ 在压缩质量谱中有较低幂 $m-\epsilon$ 的有限范数。因此可用该页 (3) 的全部收缩。合并 (3)、(6)–(8)，有
$$
             (L(m)-o(1))J_R
                   \le (1+\theta)(U(m)+o(1))J_R+C_\theta' .
$$
由 (5) 与 $U$ 一致有界，先固定充分小 $\theta$，再取固定 $\epsilon_*>0$，使 $0<\epsilon\le\epsilon_*$ 时左边系数比右边至少大 $0.01$。于是 $J_R$ 一致有界。令 $R\to\infty$ 得 $\mathbb E x^m<\infty$。从 $2.53$ 起以固定步长至多 $\epsilon_*$ 有限步到 $3$，得 (1)。

在一般联络下，[helicity 狭缝稿](../helicity/slit.md)给出的 $7/3$ 以下的幂界还不够本证明使用。此处没有证明 $Cd=0$，也没有把 $\mathsf M^2$ 的全算子当作 $H$。
