# 只观测整数半径与平方角，负差还会在成片参数上同时出现

## 1　结果

沿用[二次时钟高角稿 (1)–(10)](clocksolve.md)的全部记号和候选输入，另用 05 [单点角分布 (1)–(2)][frame]。$d_n(x)$ 是单磁试波能量减去 $2n+1+2q(x)$，$x=n/r^2$。以下结果不要求该试波是本征态。

取实际切线 $X$，正整数 $j$ 和任意固定 $L>0$。设
$$
   \mathcal W_j(L)
      =\{(r,n):r>0,\ n\in\mathbb N_+,\ |r-j|\le L,\ |n-j^2|\le Lj\}.
$$
对每对固定 $0<a<b<\infty$，以 $\operatorname{Av}_R$ 表示在 $aR\le j\le bR$ 的整数上作等权平均。则
$$
 \boxed{\quad
   \lim_{R\to\infty}\operatorname{Av}_R
          \sup_{(r,n)\in\mathcal W_j(L)} d_n(n/r^2)
      =\lim_{R\to\infty}\operatorname{Av}_R
          \inf_{(r,n)\in\mathcal W_j(L)} d_n(n/r^2)
      =d_X(1).
 \quad}                                                            \tag{1}
$$
这里 $d_X(1)$ 是高角稿第 4 节中的连续函数在一处的值。特别有
$$
   \lim_{R\to\infty}\operatorname{Av}_R d_{j^2}(1)=d_X(1).
$$
只用二次时钟的整数半径 $r=j$ 和角 $n=j^2$，二点修正只用同一个 $q_X(1)$。

**若 C 失败，存在一条实际切线和 $\delta,c>0$，使任意固定 $a,b,L$ 如上，所有充分大 $R$ 都有比例至少 $c$ 的整数 $j$ 满足**
$$
   \boxed{\qquad d_n(n/r^2)\le-\delta
                    \quad \forall (r,n)\in\mathcal W_j(L) .\qquad}   \tag{2}
$$
起算的 $R$ 可以依赖 $a,b,L$。由对角选择，对固定 $a,b$ 还可令 $L$ 随 $R$ 充分慢地趋于无穷。若 C 成立，高角稿的反向结论给出每条切线上 $d_{j^2}(1)\to0$。故 (1) 给出一项不需要连续调节角或半径的检测。它也排除仅由稀疏的孤立角异常提供全部正压力的可能。

## 2　真实标架在有界动量位移下的变化

用高角稿的
$$
 T(p;f)=\|\partial_p(W_p f)\|^2+p^{-2}\|J_0 W_p f\|^2,\qquad f=f_1 .
$$
令
$$
 T_K(p)=\langle W_p f,\min(K^2,J_0^2/p^2)W_p f\rangle,\qquad
                    0\le T_K(p)\le K^2 Z(1).
$$
对任一正紧段 $I$，
$$
 \begin{split}
 &\lim_{K\to\infty}\limsup_{R\to\infty}
       R^{-1}\int_{RI}(T(p;f)-T_K(p))\,dp=0,\\
 &\lim_{R\to\infty} R^{-1}\int_{RI}\|\partial_p(W_p f)\|^2\,dp=0 .
 \end{split}                                                       \tag{3}
$$
确实，05 的单点角分布作用在固定有界连续窗 $z\mapsto\min(K^2,z^2)$ 上给出
$$
  \lim_{R\to\infty} R^{-1}\int_{RI}T_K(p)\,dp
           = |I|\int\min(K^2,z^2)\langle J f,\mu(dz)J f\rangle .
$$
由光滑窗换成区间只需该截断的一致上盖。右边随 $K$ 增大趋于 $|I|\|\Lambda J f\|^2$，恰好等于[高角稿 (4)](clocksolve.md)给出的 $T$ 平均极限。两者相减得到第一行。径向费用是非负差的一部分，故有第二行。没有把角分布的弱极限直接用于无界二次矩。

固定 $K$，$T_K$ 有局部绝对连续代表，满足
$$
    |T_K'(p)|\le 2K^2\|f\|\|\partial_p(W_p f)\|+2K^2\|f\|^2/p
                   \qquad\text{几乎处处}.
$$
用内部旋转的整数谱逐项作差，标量截断在对数半径中的 Lipschitz 常数为 $2K^2$，再用 $W_p f$ 的局部弱导数即可。于是
$$
         \lim_{R\to\infty}R^{-1}\int_{RI}|T_K'(p)|\,dp=0 .           \tag{4}
$$
特别地，对这一绝对连续版本，$T_K(j)$ 的整数平均与相应连续平均之差趋零。**没有给未截断的 $T$ 在整数点选值。**

## 3　同时覆盖一整片时钟与角

对第 1 节窗口内的大 $j$ 有
$$
   x=n/r^2=1+O_L(1/j),\quad p_0=n/r=j+O_L(1).
$$
用[高角稿 (7)–(8)](clocksolve.md)，将其中非负项写成
$$
    G_n(x)=\int w_{r,n}(p)\,T(p;f_x)\,dp,\qquad
    w_{r,n}(p)=\sqrt x\,\frac{p}{p_0}\,
            h_n\!\left(\frac{p-p_0}{\sqrt x}\right)^2 .
$$
这些权的积分一致趋于一，非负，支于 $[j/3,3j]$，有共同上盖 $C_L e^{-\gamma(p-j)^2}$。以下每步均在 $\mathcal W_j(L)$ 先取上确界，再对 $j$ 平均。

* 将 $T(p;f_x)$ 换成 $T(p;f)$，平均绝对误差趋零。由 $|x-1|\le C_L/j$，权的上盖以及[高角稿 (5)](clocksolve.md)，误差至多为
  $$
    \frac{C_{a,b,L}}{R^2}
       \int_{aR/3}^{3bR}\sup_{1/2\le v\le2}|\partial_v T(p;f_v)|\,dp
                =O_{a,b,L}(R^{-1}).
  $$
  这里用到了 $\sum_{j\in\mathbb Z}\exp(-\gamma(p-j)^2)$ 的一致上盖。相同估计说明 $G_n$ 的窗口上确界平均有界。
* 将 $T(p;f)$ 换成 $T_K(p)$，由上述高斯和界及 (3)，先取 $R$ 的上极限再送 $K$ 到无穷，平均绝对误差趋零。
* 对固定 $K$，把 $T_K(p)$ 换成 $T_K(j)$。沿 $j$ 与 $p$ 之间的段积分 $|T_K'|$，再将 $p$ 的高斯上盖积分，则误差至多
  $$
     \frac{C_{a,b,L}}R\int_{aR/3}^{3bR}|T_K'(v)|
                   \sum_{j\in\mathbb Z} e^{-\gamma'(v-j)^2}\,dv
                             \longrightarrow0
  $$
  由 (4) 得到。最后利用权质量一致趋一，固定截断下无须另作尾部处理。

分母 $N_n(x)$ 和 $q(x)$ 在该窗口中分别一致趋于 $Z(1)>0$ 和 $q(1)$，故
$$
 \lim_{K\to\infty}\limsup_{R\to\infty}\operatorname{Av}_R
       \sup_{(r,n)\in\mathcal W_j(L)}
       \left|d_n(n/r^2)-\left(\frac{T_K(j)}{Z(1)}-q(1)\right)\right|=0 .
$$
固定 $K$ 时用 (4) 将整数平均换成连续平均，再用 (3) 前后的极限即得 (1)。所有连续参数窗口上确界都可取可测版本，由积分中的光滑移动窗、局部上盖和 $x$ 参数图连续性可知。

## 4　选取同一条实际切线

按[高角稿 (10)](clocksolve.md)，C 失败时有一条实际切线 $Y$ 和 $x_0>0$ 使 $d_Y(x_0)<0$。以 $\lambda=1/\sqrt{x_0}$ 作新长度单位并重新归一磁场，得到实际切线 $X$。高角稿第 5 节的精确单位变换给
$$
                 d_{n,X}(x)=d_{n,Y}(x_0 x).
$$
两边用高角稿 (6) 第一行后由连续性得 $d_X(1)=d_Y(x_0)$。所以在这条切线上可取 $d_X(1)<-3\delta$。由 (1)，窗口上确界的平均最终小于 $-2\delta$。按高角稿 (3)，各差在该窗口内最终都不小于 $-2\sup_{[1/2,2]}q_X$。这就给出 (2) 中独立于 $a,b,L$ 的正比例。

上述估计只把实际反例必须面对的检验集中在无须优化的整数表上。尚未从原模型的正性获得这张表的平均下界。

[frame]: ../../20261211-ising-c4-05/boost/spin.md

