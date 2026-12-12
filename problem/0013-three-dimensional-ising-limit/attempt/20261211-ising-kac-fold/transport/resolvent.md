# 二次输运的跨区导数与两个混合边际

本页直接对实向量的二次最优输运作空间切换，得到[共同报告熵预算](section.md)的确定映射版本。此处有任意剖面上的导数上盖及一维积分上盖，适合两边际各自加白噪声以后再比较。推导无需传递有限耦合强度的势函数导数。

## 结论

在同一个有限维 Euclidean 空间取两个有严格正密度、有限二阶矩的边际 $P,Q$。任意划分坐标为两组 $A,B$，假定
$$
 M=I_P(A;B)+I_Q(A;B)<\infty .
$$
令 $(X,Y)$ 为最大化 $E\langle X,Y\rangle$ 的耦合。任意实向量 $t$ 定义 $D=\operatorname{diag}(e^{t_i/2})$，取
$$
 W_t=DX+D^{-1}Y,\qquad R(t)=\frac{\partial(DX)}{\partial W_t}.
$$
两个加项都是 $W_t$ 的一 Lipschitz 函数，且 $0\le R(t)\le I$。可在同一个满概率集上同时取所有 $t$ 的导数。令
$$
 \mathcal D=M-I(X_A;Y_B)-I(Y_A;X_B).
$$
则
$$
 \boxed{\begin{aligned}
 &\int_{\mathbb R^2}
 E\|R_{AB}(t+u{\bf1}_A+v{\bf1}_B)\|_{\rm HS}^2\,du\,dv=\mathcal D,\\
 &\int_{\mathbb R}E\|R_{AB}(t+s{\bf1})\|_{\rm HS}^2\,ds
          \le \mathcal D/2,\qquad
 E\|R_{AB}(t)\|_{\rm HS}^2\le \mathcal D/4 .
 \end{aligned}}                                                       \tag{1}
$$
特别 $\mathcal D\ge0$。第一行不依赖初始剖面 $t$。改变 $t$ 没有改变最优耦合本身。

## 在和坐标上微分

给出所用的二次最优输运步骤。有限二阶矩使耦合集上的成本按弱收敛连续，故最优耦合存在。其闭支撑循环单调，即任取支撑点 $(x_i,y_i)$ 并使 $x_{k+1}=x_0$，都有 $\sum_{i=0}^k\langle x_{i+1}-x_i,y_i\rangle\le0$。否则在充分小的邻域仍有严格式，可从各邻域取等小质量的子分布，并按独立抽样循环重配以改进目标。子分布的质量可取到即使邻域重叠也能同时扣下。

固定一枚支撑点 $(x_0,y_0)$，对所有这样的有限路径取
$$
 \Phi(x)=\sup_{k,(x_i,y_i)}
 \Big\{\sum_{i=0}^{k-1}\langle x_{i+1}-x_i,y_i\rangle+
                           \langle x-x_k,y_k\rangle\Big\}.
$$
这是闭凸函数，$\Phi(x_0)=0$。对任一支撑点 $(x,y)$，用回到 $x_0$ 的闭路得 $\Phi(x)\le\langle x-x_0,y\rangle$，再把该点接在路径末端知 $y\in\partial\Phi(x)$。在剖面 $D$ 下相应的势为 $\Phi(D^{-1}\cdot)$。

先取 $t=0$，简写 $W=X+Y$。对所有 $w$，令 $x(w)$ 极小化 $\Phi(x)+|x-w|^2/2$，并取 $y(w)=w-x(w)$。极小点唯一且 $y(w)\in\partial\Phi(x(w))$，因而恢复原 $X,Y$。单调性 $\langle\delta x,\delta y\rangle\ge0$ 使两映射都是一 Lipschitz。$x(w)$ 是 $(\Phi+|\cdot|^2/2)^*$ 的梯度，可用极值处的两条支撑不等式和 Lipschitz 性直接微分。故由 Rademacher 定理及弱导数对称性，在 Lebesgue 几乎处处
$$
 R=x'(w)=R^{\mathsf T},\qquad 0\le R\le I,\qquad y'(w)=I-R .
$$
$W$ 的律绝对连续，因为任一零集在 Lipschitz 映射 $x$ 下的像仍为零集，而 $X$ 有密度。再由 Lipschitz 面积公式，$\det R=0$ 的集合在 $x$ 下的像为零集，$\det(I-R)=0$ 对 $y$ 也一样。因此以 $W$ 的概率一，$0<R<I$。在此事件上定义
$$
             L=(I-R)R^{-1}>0 .
$$

对其它任意 $D$，$w\mapsto D x(w)+D^{-1}y(w)$ 为双 Lipschitz 变换，逆向只须使用剖面势的两个一 Lipschitz 映射再各自换回单位。其在上述事件上的导数为
$$
                 (I+D^{-1}LD^{-1})D R .
$$
该矩阵可逆。用逆变换的 Lipschitz 性传递一阶余项得
$$
                R(t)=(I+D^{-1}LD^{-1})^{-1}.                        \tag{2}
$$
此推导对同一个 $w$ 同时适用于全部 $t$。

## 四个边际的密度

在上述事件上，$w\mapsto x(w),y(w),(x_A(w),y_B(w)),(y_A(w),x_B(w))$ 四个映射分别单射。确实，任一映射出现重值都使对应两对支撑图点满足 $\langle x'-x,y'-y\rangle=0$。两条次梯度不等式同时取等，故两点间整段 $(x_s,y_s)$ 均在次梯度图上。具体地 $y,y'$ 在整条 $x$ 线段上都是次梯度，可取两者的任意凸组合。由 $x(w)$ 的唯一性及在起点微分得
$$
           x'-x=R(w'-w),\qquad y'-y=(I-R)(w'-w).
$$
若 $w'\ne w$ 则两者内积严格正，矛盾。

四个映射的 Jacobian 绝对值分别为
$$
      \det R,\qquad \det R\det L,\qquad
      \det R\det L_{BB},\qquad \det R\det L_{AA}.
$$
例如第三项将 $R$ 从右提出后，只剩在 $A$ 行取单位阵、在 $B$ 行取 $L$ 的矩阵。四个行列式均正。以 $p,q,p_{AB}',p_{BA}'$ 表示相应四个输出密度。由面积公式，后两者存在，且各密度在输出值处乘相应行列式都等于 $W$ 的密度。因此
$$
 \log\frac{p(X)q(Y)}{p_{AB}'(X_A,Y_B)p_{BA}'(Y_A,X_B)}
      =\log\frac{\det L_{AA}\det L_{BB}}{\det L}
      =-\log\det(I-KK^{\mathsf T})\ge0,\qquad
 K=L_{AA}^{-1/2}L_{AB}L_{BB}^{-1/2}.                                \tag{3}
$$
最后一步为 Schur 补。左边分子分母同时除以四份单块边际密度之积。每项互信息对数的负部均可积，$M<\infty$ 与非负性继而给出两项混合互信息有限。取期望得
$$
        \mathcal D=E[-\log\det(I-KK^{\mathsf T})]
                              \ge E\|K\|_{\rm HS}^2 .                 \tag{4}
$$
不需要分别假设四项微分熵有限。

## 二维积分与点值

固定样本及起始 $t$，以下按 $t+u{\bf1}_A+v{\bf1}_B$ 计算 $D,R$。令
$$
       F(u,v)=\log\det(I+D^{-1}LD^{-1}),\qquad
       k(u,v)=\|R_{AB}\|_{\rm HS}^2 .
$$
直接微分有
$$
  \partial_u F=-\operatorname{tr}(I-R)_{AA},\qquad
  \partial_v\partial_u F=-k(u,v).
$$
在 $[-T,T]^2$ 上积分，令 $T\to\infty$。在 $(T,T)$ 函数趋零，在 $(-T,T)$ 减去 $T|A|$ 后趋于 $\log\det(D_0^{-1}LD_0^{-1})_{AA}$，其中 $D_0$ 为起始剖面。另两个角类似。故 $\int k$ 正是 (3) 右边，起始剖面因子全消。

另由 (2) 有
$$
 \partial_u R_{AB}=(I/2-R_{AA})R_{AB},\qquad
 \partial_v R_{AB}=R_{AB}(I/2-R_{BB}).
$$
因此 $|\partial_u k|,|\partial_v k|\le k$，特别
$$
                    k(u,v)\ge e^{-|u-s|-|v-r|}k(s,r).
$$
先对 $u$ 积分并取 $s=r=v$，或在两变量上同时积分并取 $s=r=0$，再取期望即得 (1)。

## 限制

若两组是正距分开的原格集合，单边联合密度对乘积的比由[有界几何相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)控制，单边再加独立噪声仍然成立。于是 (1) 对相应固定分割与任何网格都有统一上盖。即便 $\mathcal D$ 仅为常数，剖面平均的跨区导数可以很小。但由此还不能把整份 $W_t$ 换成只读 $A$ 的输入。$W_t$ 自身的条件 Poincaré 常数未受 (1) 控制，而且给出 $W_t$ 与给出单边报告是不同的条件化。
