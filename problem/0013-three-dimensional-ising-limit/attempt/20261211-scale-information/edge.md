# 独立格边观测的三次统计量与最优系数

沿用 [差分磁荷稿 (1)](vertex.md) 的原格、$A_{ijk}(u,v)$ 及条件。取
$$
 X_R(f)=A_R^{-1}\sum_x f(x/R)\sigma_x,\quad
 A_R^2=\operatorname{Var}\sum_x\psi(x/R)\sigma_x,\quad
 \ell_R=A_R^2/R^3,\quad \psi(x)=e^{-|x|^2}.
$$
与 [格 Green 报告 (1)](color.md) 同时考虑三个正向格边上的独立标准高斯变量 $\xi_{x,i}$，独立于自旋。全部边的报告为
$$
        U_{x,i}=\nabla_i \sigma_x+\sqrt{\tau_R}\,\xi_{x,i}.           \tag{1}
$$
以下 $\tau_R^3/\ell_R\to u_0\in(0,\infty)$。本端只对明确写出的统计量优化，不主张该优化遍及一切估计或整个后验。

## 等价的观测

在平移不变的全格上，(1) 与格 Green 报告 $Y$ 对预测 $\sigma$ 提供同样的信息，允许独立随机化。事实上令 $d(k)$ 为三分量的格差乘子，$\lambda=d^*d$，$P(k)=d d^*/\lambda$ 是梯度投影。$\nabla Y$ 中噪声的谱是 $\tau_R P$，加一份独立的谱 $\tau_R(I-P)$ 即可生成 (1)。从有限个位置的 $Y$ 也可这样生成两端都在该组中的一切边报告。

反向在全格上将 $U$ 作用以 $d^*/(\lambda+\epsilon)$，取 $\epsilon\downarrow0$ 的逐站均方极限。信号乘子 $\lambda/(\lambda+\epsilon)$ 有界，因自旋谱无原点原子，极限是 $\sigma$。噪声乘子的平方由可积的 $1/\lambda$ 上盖，极限正是格 Green 噪声，独立于自旋。固定 $\epsilon$ 的操作可用三角多项式一致逼近。因此对任一有限方差目标，两方向的条件期望最小误差相同。有限子域内使用带边界的观测时不直接用反向结论。

## 一族有限统计量的联合极限

令 $b_{ijk}(u,v)$ 为有穷支撑的实表，$i,j,k\in\{1,2,3\}$，$u,v\in\mathbb Z^3$。三条边记为 $p=(x,i), q=(x+u,j), r=(x+v,k)$。定义
$$
 \begin{split}
 H_R^b(x)&=\sum_{i,j,k,u,v} b_{ijk}(u,v)
   \{U_pU_qU_r-\tau_R(\mathbf1_{p=q}U_r+
                          \mathbf1_{q=r}U_p+\mathbf1_{r=p}U_q)\},\\
 Z_R^b(f)&=A_R^{-1}\sum_x f(x/R)H_R^b(x).
 \end{split}                                                        \tag{2}
$$
把边排列再把新首边的起点移至零，定义六种重排在表空间上的作用。它们对计数测度正交，记平均投影为 $S$。远端系数 $A$ 满足 $SA=A$。沿任一 $X_R\Rightarrow X$ 的子列，对任意固定有限多个 $b$ 同时有
$$
 \left(X_R,(Z_R^b)_b\right)\ \Longrightarrow\
       \left(X,\big(\langle b,A\rangle X+\sqrt{6u_0}\,W_{S b}\big)_b\right), \tag{3}
$$
其中内积在表空间 $\ell^2$ 中取。$W$ 与 $X$ 独立，是按表线性索引的联合白噪声，
$$
               E W_c(f)W_d(g)=\langle c,d\rangle\int f g .
$$

**证明。** 先给定全部自旋，按 $\xi$ 的 Wick 次数展开 (2)。零次项为用 $\nabla\sigma$ 替换 $U$ 后的三次单项式和，记为 $F^b(x)$。一、二次项在给定自旋下均值为零，不相交的格边邻域之间正交，固定表下系数除去 $\tau_R^{1/2},\tau_R$ 后一致有界。因此归一化总和的方差为 $O_{b,f}((\tau_R+\tau_R^2)/\ell_R)=o(1)$。

零次项的远端系数恰为 $\langle b,A\rangle$。写 $L_x=F^b(x)-\langle b,A\rangle\sigma_x$。由 [奇块首项 (3)](../20261211-tangent-uniqueness/higher/odd-projection.md)，
$$
             |E L_0 L_x|\le C_b G(x)(1+|x|)^{-\eta}
$$
对某个 $\eta>0$ 成立。具体对各个相隔远的单项式展开，近端的主系数相消，固定外块与原点的奇磁矩由 Wick 以 $C_b G(x)$ 上盖。有限个近对增大常数即可。故 $A_R^{-1}\sum_x f(x/R)L_x$ 在均方中趋零。可先用固定大距离 $N$ 分割，近部方差 $O_{b,f,N}(\ell_R^{-1})$，远部以 $C_b N^{-\eta} E X_R(|f|)^2$ 上盖。

三次项等于 $\tau_R^{3/2}$ 乘独立白噪声中固定的三阶 Wick 多项式，与自旋无关。它有限依赖，按 [三次混沌稿](chaos.md) 末节的累积量估计给联合高斯极限。两张表的该多项式间的协方差对相对位移求和，三槽必须一一跨配，选定一种排列后重新锚定的平移唯一，故恰为 $6\langle S b,S c\rangle$。即使边重复，六种 Wick 配对也都计数。统一二阶上盖如同 [该稿](chaos.md) 给场律紧性。证毕。

## 最优精度

对 $\langle b,A\rangle\ne0$，将 $Z^b_R$ 除以该数。由 (3) 得到白噪声的强度为
$$
        6u_0\|S b\|^2/\langle b,A\rangle^2 .
$$
在一切固定有限表上取下确界，得到
$$
          u_0/I_3,\qquad
          \boxed{\ I_3=\tfrac16\sum_{i,j,k,u,v} A_{ijk}(u,v)^2
                                         \ \in (0,\infty).\ }      \tag{4}
$$
下盖是 Cauchy–Schwarz，上盖取 $A$ 在三起点直径不超过 $N$ 上的截断；此截断与 $S$ 交换，误差由 [平方和幂尾 (1)](vertex.md) 控制。这里先固定 $N$ 取格距极限再令 $N\to\infty$。任何有限组 (3) 的极限试验经表空间正交分解，都等价于信号方向上的一份白噪声报告加若干纯噪声，因此这组极限试验的精度也不超过 $I_3/u_0$。此处的等价只在已取出的联合极限中使用，不自动传递到随 $R$ 变化的决策规则。

作为直接推论，取紧支光滑实窗 $g$，对实际全格报告有
$$
 \limsup_R E\operatorname{Var}(X_R(g)\mid U)
 \le E\operatorname{Var}(X(g)\mid X+\sqrt{u_0/I_3}\,W).             \tag{5}
$$
先对极限报告的有限组光滑读数，用有界连续函数作预测，应用截断表的 (3)。取 $N\to\infty$，再以这类函数逼近条件均值，误差中 $X_R(g)$ 的一致可积性由 Wick 保证。局部版本可将右边的观测限制在开集内，左边只须有这些紧支内窗及其格上固定步数邻带。

## 光滑格差本身的代价

作为对照，对任意固定紧支光滑 $g$，
$$
 \operatorname{Var}\left(A_R^{-1}\sum_x g(x/R)\nabla_i\sigma_x\right)
                      \le C_g R^{-2}
$$
由格分部求和及二点行和立即得到。这与 (3) 的非零三次信号系数可以并存。三次响应把单位格的局部确定规则传到任意场切线，仍须额外步骤才能比较不同的场切线。
