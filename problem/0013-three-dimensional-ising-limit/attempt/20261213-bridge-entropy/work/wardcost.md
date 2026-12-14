# 把裸点平方制备成三维原格上最近邻铁磁直线的退火响应

## 1　结论和限制

沿用[裸点平方 (1)–(2)](squaremotionpoint.md)及全部候选条件，仍只在简单周期分支内。本文的制备引理只用最近邻原格的有限条件代数。用[全平移线性稿](rootsymmetric.md)的 $A=F+N$，$m\ge2$，记 $w_x=\chi(x/L)$，$S=\sum w_x A_x$，真空期望为 $\langle\cdot\rangle$。以下为纸面候选。

取黑白子格 $\mathcal B,\mathcal W$，按三坐标和的奇偶划分。存在固定偶数 $k\ge4$、$\lambda>0$ 和一族随机实键表 $d=d^{(L)}$，使下列结论成立。

* 键表仅改有限区域中的最近邻键，各增量有不依赖 $L$ 的整数上界和下界。随机性来自独立有限块，依赖距离一致有界，联合分布不依赖 $t$。每个样本都走过原模型的**直线** $\beta_e(t)=\beta_c+t d_e$，在同一开区间 $|t|<t_0$ 内全图严格铁磁。
* 写 $B_e=\sigma_i\sigma_j$，$V_d=\sum_e d_e B_e$。对任意只读黑站的有界 $P$，在有限 $L$ 精确有
$$
  \boxed{\quad
    \frac{\mathbf E_d\langle P e^{t V_d}\rangle}
         {\mathbf E_d\langle e^{t V_d}\rangle}
    =\langle P\rangle+\lambda t^k\langle P S\rangle
        +\frac{\lambda^2 t^{2k}}{2}
             \operatorname{Cov}(P,S^2)+O_{P,L}(t^{2k+1}) .
  \quad}                                                           \tag{1}
$$
  其余一至 $2k$ 阶系数全部为零。左边先平均未归一权，再作一次归一，属于退火口径。[另稿](wardcostquenched.md)实现对逐样本归一磁矩的直接比较。

因此对 $P=P_z=\prod_i\sigma_{z_i}$，各点在黑格且各轴投影按[裸点平方第 1 节](squaremotionpoint.md)分离，先取系数再送 $L\to\infty$，$t^k,t^{2k}$ 两阶系数分别是
$$
   \lambda\mathcal D M_j(z)+O(R^{-jd-\eta}),\qquad
   \tfrac12\lambda^2\mathcal D^2 M_j(z)+O(R^{-jd-\eta}).
$$
这里 $\mathcal D=jd+\sum_i z_i\cdot\nabla_i^c$。沿固定通用形状将每个磁点取到最近黑站，[裸点平方 (2)](squaremotionpoint.md)的结论不变，因为两种取整相差有界，二阶主项按格差分仅变 $O(R^{-jd-1})$。特别有一张固定有理表，其 $2k$ 阶系数除以 $M_j$ 后的对数尺度积分有严格正线性漂移。用黑站的目的是让全部所需单项具有共同边数奇偶性。

## 2　消去白站

给定黑站全部自旋，白站条件独立，均值是邻站和乘 $\beta_c$ 的双曲正切。记 $\Pi$ 为这份条件期望，$D_x$ 是 $A_x$ 读到的白站集。设
$$
        a_x=w_x\Pi A_x,\qquad
        v_x=\sum_{y:D_y\cap D_x\ne\varnothing}
          w_xw_y\{\Pi(A_x A_y)-\Pi A_x\Pi A_y\}.
$$
若 $D_x$ 为空就取 $v_x=0$。于是
$$
       \Pi S=\sum_x a_x,\qquad
       \Pi S^2=\Big(\sum_x a_x\Big)^2+\sum_x v_x .
$$
$a_x,v_x$ 均为有界、有限支撑、偶数次黑站多项式，支撑半径与系数绝对和有一致上界。故模 $t^{2k+1}$ 有
$$
  \Pi e^{\lambda t^k S}
     =\prod_{x:w_x\ne0}
            \Big(1+\lambda t^k a_x+
                  \tfrac12\lambda^2 t^{2k}(a_x^2+v_x)\Big).        \tag{2}
$$
这些式子只涉及有限次加乘，不要求指数余项对 $L$ 一致。

## 3　将每个局部因子换成独立改键

将任意黑站偶单项的各站两两配对，沿原格最近邻路连接每对。每条路长为偶数，边自旋乘积即两端自旋乘积。故单项是偶数个 $B_e$ 的积，常数允许空积。因局部表的大小固定，全部路径可限制在固定邻域内，有共同长度上界。取偶数 $k$ 大于该上界。由于 $B_e^2=1$，任意上述单项都能写成恰好 $r$ 个 $B_e$ 的乘积，对每个 $r=k,k+2,\ldots,2k$ 皆可。

写 $u=\tanh t$。将 (2) 第 $x$ 个因子中 $t$ 换成 $\operatorname{arctanh}u$，保留至 $u^{2k}$，得
$$
                1+\sum_{\alpha} c_{x,\alpha}
                         u^{r_\alpha}\prod_{a=1}^{r_\alpha}B_{e_{\alpha,a}} .
$$
$r_\alpha$ 是上述偶数。这里不能只把 $u^k$ 当成 $t^k$，中间各偶阶都作了补偿。固定 $k$ 后，$\sum_\alpha |c_{x,\alpha}|\le C_k\lambda$ 一致。取 $\lambda$ 足够小使其小于 $1/2$。

对每项给一组私有符号 $\eta_{\alpha,a}=\pm1$，即使边相同也使用不同的符号。第 $x$ 组的概率密度相对全部独立公平符号取
$$
                   1+\sum_\alpha c_{x,\alpha}
                                     \prod_{a=1}^{r_\alpha}\eta_{\alpha,a}.
$$
它严格为正，均值一，任意少于 $k$ 个符号保持独立公平。不同 $x$ 的组互相独立。将每枚符号加到自己所标的键上，得到 $d_e$。每站只产生固定数目的有界程符号，每条边的总重数一致有界。令 $n_x$ 为该组符号总数。对固定自旋表，有精确恒等式
$$
  (\cosh t)^{-n_x}
      \mathbf E\exp\Big(t\sum_{\alpha,a}
                         \eta_{\alpha,a} B_{e_{\alpha,a}}\Big)
      =1+\sum_\alpha c_{x,\alpha}
                 u^{r_\alpha}\prod_a B_{e_{\alpha,a}}.
$$
对 $x$ 作乘积，全局常数在配分比中消去。由 (2) 得 (1)，使用 $\langle S\rangle=0$。若要求立方协变，可对每一局部因子的路径选取使用全部立方像，系数平均，每个像仍用私有符号。径向截断在中心保持立方对称，内部平坦区的分布在保黑白的格平移下也一致。

## 4　单侧比较的边界

这里的混合律有一个直接对照。把各组密度全换成一，每枚符号独立，退火后的磁律严格等于原格，任意小 $t$ 都一样。两种键表在低于 $k$ 个符号上完全相同，却在第 $k$ 阶出现有号的伸缩导数。若只检验二阶方向，可去掉 $a_x$ 并在 $u^{2k}$ 阶放入任选的黑站偶读数，正负均可。故不能以每条样本路径都保持最近邻铁磁作为所有这种比较的单侧性依据。此处未证明单一确定键表给上述漂移，也未证明固定非零 $t$ 时临界。
