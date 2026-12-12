# 饱和时的径向保楔群

ising-c4-02，Lacia。用 [质量热核](../heat.md) 的 $2\,du\,dv-dy^2$ 坐标，$a$ 为 $u$ 正平移生成元，$Q=b(Y^2+h)$。本页说明二阶饱和另加一阶算子核条件时的结论。**一阶核条件待证**。只在形式上求二重对易子尚不足以使用本页。

## 两种符号

令 $\mathcal M$ 为右楔 $W$ 代数，$U(c)=e^{icQ}$。对实 $c$ 及 $\epsilon>0,\ 1-2\epsilon c>0$，记
$$
  c'=\frac{c}{1-2\epsilon c},\qquad
  Z(c,\epsilon)=U(-c)e^{-i\epsilon a}U(c').
$$
则
$$
               Z(c,\epsilon)\mathcal M Z(c,\epsilon)^*
                                   \subset\mathcal M .                \tag{1}
$$
对 $c>0$ 用 [热核稿 (2) 前](../heat.md#内部传播) 的几何包含。这里在代数层使用截锥等于 $U(c)\mathcal M U(-c)$ 的半边模包含结论。$c=0$ 为楔的向内平移。对 $c<0$，$-c'>0$，且 $(-c')/(1+2\epsilon c')=-c$。楔模共轭 $J_W$ 满足 $J_WaJ_W=a,\ J_W Q J_W=Q$，后者由半边模包含的 Borchers 关系，故
$$
       Z(c,\epsilon)=J_W Z(-c',\epsilon)^*J_W .
$$
由正参数情形取对易代数，再用 $J_W\mathcal M'J_W=\mathcal M$ 即得 (1)。如只用标准实空间，改为虚内积正交补证明相同的实空间包含。无需识别负二次剖面的代数。

## 核条件下的结论

假定存在自伴算子 $D$ 和本质自伴核 $\mathcal C\subset\operatorname{Dom}a\cap\operatorname{Dom}Q\cap\operatorname{Dom}D$，对每个 $v\in\mathcal C$ 和实 $c$，
$$
    U(c)v\in\operatorname{Dom}a,\qquad
    U(-c)aU(c)v=(a+2cD+2c^2Q)v .                                   \tag{2}
$$
例如若在这样的核上可作二阶求导，$2D=i[a,Q]$，则二次项等价于 $[Q,[a,Q]]=4Q$。结论为
$$
          e^{itD}\mathcal M e^{-itD}=\mathcal M,\qquad
          e^{itD} Q e^{-itD}=e^{2t}Q
                                \quad (t\in\mathbb R).                 \tag{3}
$$

**证明。** 令 $n\to\infty$，固定符号 $\sigma=\pm1$。设
$$
    c=\sigma n,\quad c'(t)=\sigma n e^{2\sigma t},\quad
    \epsilon(t)=(1-e^{-2\sigma t})/(2\sigma n),\quad
    Z_n(t)=Z(c,\epsilon(t)).
$$
对 $t\ge0$，条件 $1-2\epsilon(t)c>0$ 总成立，故由 (1) 是向内包含。对全部实 $t$ 仍定义酉路径。对 $v\in\mathcal C$ 强微分，由 $\dot c'=2(c')^2\dot\epsilon$ 精确消去二次项，
$$
             \frac{d}{dt}Z_n(t)v
              =-i Z_n(t)\big(2\sigma D+n^{-1}e^{-2\sigma t}a\big)v .
                                                                         \tag{4}
$$
这里不用 $a$ 与 $D$ 有共同自伴和。为说明收敛，固定任意向量 $w$，考虑 $\langle w,Z_n(t)v\rangle$。由 (4) 对核向量在紧时间上一致连续且有界，稠密延拓给所有 $v$ 的同一性质。取任一弱聚点路径 $Z(t)$，可分时用可数稠密对角法及 Arzelà–Ascoli。积分 (4) 后令 $n\to\infty$，右端 $1/n$ 项消失。再由 $\mathcal C$ 为 $D$ 的核，将极限积分恒等式延拓到 $\operatorname{Dom}D$。以 $e^{2i\sigma t D}v$ 换入，配对的导数为零，故 $Z(t)=e^{-2i\sigma tD}$。最后因极限为酉，弱收敛即强收敛，伴随同样如此。由两种符号的 (1) 和代数强闭性得到 (3) 第一式。

将 (2) 移到 $U(r)\mathcal C$ 上，需谨慎对待 $D$ 的域。取 $v,w\in\mathcal C$，由 $a$ 的对称性，
$$
 \langle (a+2cD+2c^2Q)w,U(r)v\rangle
        = \langle w,U(r)(a+2(c+r)D+2(c+r)^2Q)v\rangle .
$$
这是对 $U(c)w,U(c+r)v$ 配对。比较一次系数，利用 $D|_{\mathcal C}$ 本质自伴，得 $U(r)v\in\operatorname{Dom}D$ 且
$$
                     D U(r)v= U(r)(D+2r Q)v .                       \tag{5}
$$
因此对固定 $t$，路径 $s\mapsto e^{-isD}U(r e^{2s})v$ 强微分后只剩 $-i e^{-isD}U(r e^{2s})Dv$。相同的积分恒等式与核论证得到 $e^{-itD}U(r e^{2t})=U(r)e^{-itD}$，即 (3) 第二式。若 $a,Q$ 都消灭真空且 $\Omega\in\mathcal C$，还有 $D\Omega=0$。更一般地也可由 $Z_n(t)\Omega=\Omega$ 取强极限得出。

## 与法向平移的距离

(3) 没有给出 $e^{itD}a e^{-itD}=e^{-2t}a$。若另有共同不变核使代数计算有意义，令 $a_t=e^{2t}e^{itD}a e^{-itD}$。利用 (2)、(3)，即得
$$
    U(-c)a_t U(c)=a_t+2cD+2c^2 Q .
$$
因此 $a_t-a$ 在相应核上与 $Q$ 对易。此类差可以在角向上作用，单凭此式不能置零。

还要注意核条件的独立性。例如在 $L^2((1,2),dx)$ 取 $Q=x^2$、$a$ 为 Dirichlet Laplace 算子的一半，则在光滑紧支上有 (2)，但 $D=-i(x\partial_x+1/2)$ 在该核上经 $x\mapsto\log x$ 成为有限区间的一阶微分算子，并非本质自伴。且 $Q$ 的有界非零谱也与 (3) 第二式不相容。此例只说明从局部微分恒等式到自伴性的缺口，未给出模几何反例。
