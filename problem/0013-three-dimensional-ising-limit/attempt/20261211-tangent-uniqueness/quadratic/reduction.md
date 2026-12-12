# 二次自旋观测的高斯比较与二度点消元

在任意有限零场铁磁 Ising 系统，记 $J_{ij}\ge0$ 为指数中的耦合，$G_{ij}=E\sigma_i\sigma_j$，$D=G^{-1}$。用所有无序异点对 $i<j$ 作行列指标，包括 $J_{ij}=0$ 的点对。定义
$$
 C_{ij,kl}=\operatorname{Cov}(\sigma_i\sigma_j,\sigma_k\sigma_l),
 \qquad K_{ij,kl}=D_{ik}D_{jl}+D_{il}D_{jk},
 \qquad d(p)=\tfrac12\sinh^2(2p).
$$
本文证明，若有限图可逐个消去当前度数不超过二的顶点，每次把所余的两位邻居连边，则
$$
 K-C^{-1}\succeq\operatorname{diag}\{d(J_{ij})\}_{i<j}.             \tag{1}
$$
这包括所有树宽不超过二的有限图。[四站证书](four.md)还允许消元后剩余图为完整四站图。对任意有限图，每次这样的消元都把 (1) 归约到剩余图的同一猜测。一般有限图及三维立方格的结论仍待证。

本页记录一条独立的有限图路线。[主稿的定端四点下界](../paper/pointwise.tex)只用换源、二访和全尺度泡界，无需本页的矩阵猜测。[等温线比较](../field/crossover.md)另述猜测中一个特殊方向的用途。

## 原格路线

* [动量分裂熵](split.md)构造非负可加损失。若文中的显式累计差沿任一发散子列有上界，所有方差归一二点切线都相同且径向。未证原格满足这个充分条件。
* [正源二次对偶](overlap.md)在全尺度泡界下证明任意有限非负权的四阶缺口与重叠线性投影能量双向可比，并给出二幂格胞放大的比较式。
* [分处两站的投影](projection.md)计算共享动量带的可加首项，给出两点比与投影范数比之间的对数精度。
* [动量带刚性](rigidity.md)把二点唯一性归约到不含场规范的重叠谱，无需假设旋转对称性。
* [单站偏置重叠](offset.md)在径向切线条件下，只需两次线性预测的一个原格标量有极限。[有限观察盒](window.md)把它变成无内层极限的有限矩阵数列。
* [重叠谱单调性](slope.md)给两种谱的严格斜率比较。[尖锐上界](sharp.md)给出单站读数与库仑切线的关系。原格标量的实际收敛及全部高阶切线的选择尚未解决。

## 有限图路线

* 下文推导等价形式、二度点消元和一个过强推广的反例。三阶矩阵的符号验证见 [minor.py](minor.py)。
* [四站证书](four.md)用 [four.py](four.py) 保留全部六个耦合，验证 (1)。
* [两点粘接](gluing.md)给出分隔集大小至多二时的精确余项，并提出一个足以把 (1) 沿任意共同边粘接的加强。四站证书只证明 (1)，未验证这一加强。

## 为什么检查这个矩阵

设
$$
 B=G\circ G,\quad P_{ij,x}=G_{ix}G_{jx},\quad
 U_{ij,kl}=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)/2.
$$
匹配协方差的中心高斯向量 $Z$ 的二次型 $Z_i Z_j$ 在剔除常数及全部 $Z_x^2$ 的线性投影后，协方差为
$$
 K^{-1}=C+2U-2PB^{-1}P^\top .
$$
事实上，含对角的高斯协方差作用在对称矩阵上为 $A\mapsto2GAG$。逆算子 $H\mapsto DHD/2$ 的双线性型在零对角对称矩阵上正好是 $K$，其中 $H_{ij}=H_{ji}$ 只用一个坐标。对应的 Schur 补由 Wick 公式给出上式。$C$ 正定来自有限耦合、全支撑和不同 Walsh 字符的线性无关。因而猜测 $U\preceq PB^{-1}P^\top$ 等价于 $K-C^{-1}\succeq0$。若再纳入 $ii$ 标签，差矩阵的这几行列都是零。

等价地，令 $L$ 为任意中心化二次自旋多项式，取
$$
 H=E[L\sigma\sigma^\top],\qquad
 \mathcal R(L)=\tfrac12\operatorname{tr}(DHDH)-E L^2.
$$
从 $H=C\dot J$ 得 (1) 等价于
$$
 \mathcal R(L)\ge\sum_{i<j}d(J_{ij})H_{ij}^2.                     \tag{2}
$$
计算中可把 $L$ 视为沿 $J+s\dot J$ 的对数密度导数。对 $s\ne0$ 的铁磁性无需作假设。

## 消去一站

取仅与 $a,b$ 有联结的站 $o$，相应耦合为 $p,q\ge0$，记剩余自旋为 $X$。若只剩一位邻居，可用零耦合补齐，只有一二站的系统直接满足 (1)。记 $S=X_a X_b$，
$$
 u=\tanh(p+q),\qquad v=\tanh(p-q),\qquad
 m=E[\sigma_o\mid X]=w^\top X=\tfrac{u+v}2 X_a+\tfrac{u-v}2 X_b.
$$
对 $o$ 求和后，剩余系统 $g=E XX^\top$ 的唯一耦合变化是 $J_{ab}\mapsto J_{ab}+h$，其中
$$
 h=\tfrac12\log\frac{\cosh(p+q)}{\cosh(p-q)}
   =\operatorname{arctanh}(\tanh p\tanh q).
$$
置 $Y=\sigma_o-m$，$V=E[Y^2\mid X]=1-m^2$，$t=EV$。按条件期望分解
$$
 L=L_0+Y f,\qquad L_0=E[L\mid X],\qquad f=z^\top X.
$$
关键是 $L_0$ 仍为二次多项式。令 $H_0=E[L_0XX^\top]$，$k=E[XYL]=E[XVf]$，$t'=E[Y^2 L]=E[V L_0]-2E[mV f]$。用坐标 $(X,Y)$，原协方差是 $\operatorname{diag}(g,t)$，其一阶变化的三个块为 $H_0,k,t'$。故有准确分解
$$
 \mathcal R(L)=\mathcal R_0(L_0)+\frac{k^\top g^{-1}k}{t}
                      -E[V f^2]+\frac{(t')^2}{2t^2}.                \tag{3}
$$

### 与两位邻居正交的部分

在线性自旋空间 $\mathcal L$ 中用 $E[f_1 f_2]$ 作内积，令 $T$ 是乘以 $V$ 后再正交投影回 $\mathcal L$。这是自伴正算子。由 $V$ 是 $S$ 的仿射函数，空间 $E_0=\operatorname{span}(X_a,X_b)$ 和正交补均在 $T$ 下不变。若 $f_\perp\perp E_0$，则
$$
 E[(V-t) f_\perp^2]=-\tfrac12(u^2-v^2)
  \kappa_4(X_a,X_b,f_\perp,f_\perp)\ge0 .
$$
这里使用 [Ding–Song–Sun 推论 1.3](https://arxiv.org/abs/2107.09243) 对任意带号外场的逐对协方差在零场取极大，对方向 $f_\perp$ 求二阶导数。故 $T|_{E_0^\perp}\succeq t I$。式 (3) 的中间两项为 $\langle f,(T^2/t-T) f\rangle$，其正交补贡献非负。$t'$、$H_{oa}$、$H_{ob}$ 均与 $f_\perp$ 无关，可只计算 $f\in E_0$。

### 三站的局部二次型

令 $r=E S$，$x=H_{ab}$，$y=H_{oa}$，$z'=H_{ob}$。下文把 $z'$ 简记为 $z$。给定 $S=1$ 或 $-1$，条件均值 $m$ 分别等于 $u X_a$、$v X_a$，条件方差分别是 $V_+=1-u^2$、$V_-=1-v^2$。记 $P_\pm=(1\pm r)/2$，$t=P_+V_++P_-V_-$。当 $f\in E_0$ 时，$V f$ 是这两个条件均值的变化，分别为 $\dot u X_a$、$\dot v X_a$，其中
$$
 \dot u=\frac{y+z-ux}{1+r},\qquad
 \dot v=\frac{y-z+vx}{1-r}.
$$
这也可直接由 $H_{oi}=(H_0w+k)_i$ 对 $i=a,b$ 读出。代入 (3) 给出
$$
 \begin{aligned}
 t'&=\tfrac12(u^2-v^2)x-u(y+z)-v(y-z),\\
 \mathcal R(L)-\mathcal R_0(L_0)&\ge
 P_+(1/t-1/V_+)\dot u^2+P_-(1/t-1/V_-)\dot v^2+(t')^2/(2t^2).
 \end{aligned}                                                      \tag{4}
$$
右边只依赖三站的量。由 GKS，$r\ge\tanh h$。对所有 $\tanh h\le r<1$，(4) 的右边有下界
$$
                 d(p)y^2+d(q)z^2-d(h)x^2 .                         \tag{5}
$$

这里给出 (5) 的有限多项式证书。用
$$
 A=e^{2p},\quad B'=e^{2q},\quad C'=\exp[2(\operatorname{arctanh}r-h)] .
$$
三者皆至少为一，以下在代数式中将它们记作 $a,b,c$。代入
$$
 u=\frac{ab-1}{ab+1},\qquad v=\frac{a-b}{a+b},\qquad
 r=\frac{c(ab+1)-(a+b)}{c(ab+1)+(a+b)},\quad
 \tanh h=\frac{ab+1-a-b}{ab+1+a+b}.
$$
写 $M$ 为 (4) 右边扣掉 (5) 后在 $x,y,z$ 的对称矩阵，
$$
 T_0=\operatorname{diag}((a+b)(ab+1),a,b),\qquad
 c_0=\frac{(a^2-1)(b^2-1)(c^2-1)}{16abc(ab+ac+bc+1)^2}.
$$
在 $a,b,c>1$ 中，$T_0 M T_0/c_0$ 的矩阵元均为整数系数多项式。按 $y,z,x$ 顺序取其前导主子式，再把 $a,b,c$ 各替换为 $1+A_1,1+B_1,1+C_1$。三个多项式的非零系数如下。

| 阶 | 项数 | 最小系数 | 最大系数 |
| --- | ---: | ---: | ---: |
| 1 | 48 | 1 | 60 |
| 2 | 241 | 2 | 25712 |
| 3 | 488 | 8 | 14114240 |

[逐系数核验](minor.py)从 (4) 和 (5) 直接作有理函数运算，运行命令为 `uv run --with sympy python -B minor.py`。按 Sylvester 判据得内部正定，连续性给边界半正定。这证明 (5)。

## 归纳

若剩余图成立 (1)，则 $ab$ 上已有的系数为 $d(J_{ab}+h)$，在 (5) 中扣去 $d(h)$ 后仍至少为 $d(J_{ab})$，因为 $d$ 在非负轴凸且 $d(0)=0$。新增两项恰支付 $oa,ob$ 所需的下界，其余旧系数保持。故原图成立 (1)。若 $o$ 为孤立点，(3) 中 $V=t=1$、$t'=0$，结论直接从剩余图推出。

## 一种加强为何失败

用双无源电流的分量划分 $\Pi$，设 $p_S=\Pr(S\in\Pi)$，其中 $S$ 为非空顶点子集。对任意分量函数 $F$ 考虑
$$
 \operatorname{Var}\sum_{S\in\Pi} F(S)\ \ge \min_b E\sum_{S\in\Pi}\left(F(S)-\sum_{i\in S}b_i\right)^2 .       \tag{6}
$$
这个加强在耦合全为 $\epsilon>0$ 的三角形上已经失败。令 $f_S=p_S F(S)$，$N_{iS}=\mathbf1_{i\in S}$。左边减右边为 $f^\top[H+N^\top B^{-1}N]f$，其中 $H_{ST}=\Pr(S,T\in\Pi)/(p_S p_T)-1$ 对不交 $S,T$ 成立，其余情形 $H_{ST}=-1$。这里 $B$ 为同簇概率矩阵，即 $G\circ G$。取 $f$ 在三个二元集上等于一，在全集上等于负一，其余为零。支撑上的集合两两相交，故差值为 $-4+\mathbf1^\top B^{-1}\mathbf1$，在 $\epsilon\downarrow0$ 时趋于 $-1$。每个 $p_S$ 对 $\epsilon>0$ 都严格为正。这并未否定特殊的两标分量函数所对应的原猜测。
