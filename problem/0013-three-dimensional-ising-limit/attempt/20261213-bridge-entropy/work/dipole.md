# 原格六键星上的三阶磁响应

## 1　只用实磁场和最近邻键

[三条格线](trilinear.md)把高频信号变成了三体作用。本稿去掉三体耦合和非局域滤波。用有限程相关的随机外场，单个样本只有最近邻铁磁键和实线性场。下文是纸面候选。用[单磁源尝试的六边星第 3 节][sign]、[差分 (1)][df]、[随机磁场第 1 节][rf]的赔率比较、[热变形的基本输入 (1)–(2)][in]和结果库 [signed-magnetic-rank-one][db] 及各自条件。应用到淬火全空间见[体压力与场律](quenched.md)，应用到有限剂量的复零点见[六条射线](ray.md)。

在题定三维原格上写
$$
 D_{x,v}=\sigma_x-\sigma_{x+v},\qquad
 S_x=\sum_{v\in V}\sigma_{x+v},\quad D_x=6\sigma_x-S_x,
                 \qquad V=\{\pm e_1,\pm e_2,\pm e_3\}.
$$
各站 $x$ 独立取有界实六维向量 $\zeta_x$，均值零，协方差 $I$，三阶矩张量为 $\nu\,{\bf1}^{\otimes3}$。这里的 $\nu$ 可非零。可取 $u={\bf1}/\sqrt6$，
$$
 \zeta_x=(I-uu^\top)\xi_x+u B_x .
$$
$\xi_x$ 的六个分量为独立公平号，$B_x$ 独立，取 $\sqrt2,-1/\sqrt2$ 的概率为 $1/3,2/3$。有 $\nu=E B_x^3/6^{3/2}$。将 $B_x$ 翻号或换成公平号，协方差完全不变。

对实表 $t_x$，在 Gibbs 指数加
$$
 W_x=t_x\sum_v\zeta_{x,v}D_{x,v}
                       -\frac{t_x^2}2\sum_v D_{x,v}^2 .             \tag{1}
$$
每个站累加 $W_x$。由于 $D_{x,v}^2=2-2\sigma_x\sigma_{x+v}$，这等于给边 $xy$ 加 $t_x^2+t_y^2$，另加常数 $-6\sum_x t_x^2$ 与真实磁场
$$
                   h_x=\sum_v(t_x\zeta_{x,v}
                                 -t_{x-v}\zeta_{x-v,v}).
$$
故只要表绝对可和，每份样本都有 $\sum h_x=0$。全空间常量表的盒和也只有跨界项，体平均趋零。场的均值、协方差对上面三种环境精确相同。取 $t_x=t$ 时谱密度是 $t^2\sum_{v\in V}|1-e^{ip\cdot v}|^2$。没有使用外加的随机均匀磁场。

底律 $\mu$ 可选原 $\beta_c$，这时实际总键有二阶补偿。也可把底律先选成 $\beta_c-t_x^2-t_y^2$，这时**实际总键精确等于 $\beta_c$**。下文先说明为什么有效磁场系数严格不为零，再给两种底律共用的估计。

## 2　一处严格符号

$\ell$ 是原临界的远磁首项，$\ell(\sigma_0)=1$。则
$$
             m=\ell(D_0^3)\le-72,\qquad \Gamma=\nu m/6.              \tag{2}
$$
事实上 $\ell(D_0)=0$。记 $S=S_0$，对原格单站取条件期望，
$$
 E[D_0^3+54D_0\mid\sigma_{\ne0}]
       =(540+18S^2)\tanh(\beta_c S)-162S-S^3=:F(S).
$$
在 $S=-6,-4,\ldots,6$ 上 $F(S)+12 S$ 严格递减。给出有理数核算。由[六边星第 3 节][sign]，$5/13\le v=\tanh(2\beta_c)<0.48$，上界用 $\beta_c<1.520/6$。函数奇，正半轴依次为
$$
 F_j(v)=\left(0,\ 612v-332,\ 
              828\frac{2v}{1+v^2}-712,\ 
              1188\frac{3v+v^3}{1+3v^2}-1188\right)_j,\quad 0\le j\le3.
$$
各项关于 $v$ 非减。以下有限下界可直接复算。

~~~python
from fractions import Fraction as Q

def star(v):
    return (0, 612*v-332, 1656*v/(1+v*v)-712,
            1188*(3*v+v**3)/(1+3*v*v)-1188)

assert min(star(Q(k,1000))[j-1] - star(Q(k+1,1000))[j]
           for k in range(380,480) for j in (1,2,3)) == Q(5212703,192250) > 24
~~~

由 FKG，$E[(F(S)+12 S)\sigma_y]\le0$ 对所有远 $y$ 成立。除以 $G(y)$ 送远，$\ell(S)=6$ 即得 (2)。结论用到真实离散自旋和临界耦合的粗区间，不需要判别三次系数的各个 Fourier 分量。

## 3　平均以前的局部展开

$\mathbf E$ 只平均环境。取一个或两个底律独立副本，环境相同，分量可用不同的参数 $t_{x,a}$，允许复值且 $|t_{x,a}|\le u_x\le c$。对每站有
$$
 \begin{split}
 \log\mathbf E\exp\{\textstyle\sum_a W_{x,a}\}
  ={}&\sum_{a<b}t_{x,a}t_{x,b} \sum_v D_{x,v}^{a}D_{x,v}^{b}\\
     &+\frac{\nu}{6}\left(\textstyle\sum_a t_{x,a}D_x^a\right)^3
                              +O(u_x^4).                             \tag{3}
 \end{split}
$$
这是逐自旋图样一致的 Taylor 展开，对数取零附近的分支。均值零、协方差为一正好消掉同一副本的二次项。一次用一副本，二次矩用双副本。只保留各层的 $\Gamma t_{x,a}^3\sigma_x^a$ 后，三类余项是
$$
       D_{x,v}^1D_{x,v}^2,\qquad
       (D_x^a)^2D_x^b\ (a\ne b),\qquad
       E_x=D_x^3-m\sigma_x .                                        \tag{4}
$$
前两类在各层独立的零场底律下均值为零，第三类亦然。这些余项的估计强度不同。

## 4　离开临界点仍可用的磁首项

取
$$
  1/2<\alpha\le\beta<3/4,\quad
  c(s/r)^\beta\le g_r/g_s\le C(s/r)^\alpha,\quad
  M_R=R^3 g_R,\qquad t_*=M_R^{-1/3}.
$$
$\beta$ 在此处仅为滑动指数。固定 $C_0$。允许底律 $\mu$ 是任意零场最近邻自由态，
$$
                  0\le\beta_c-J_e^0\le C_0 t_*^2 .
$$
$\mu$ 唯一，由零场 GKS 和原临界无自发磁化。用 $Q_r^0$ 表此律下取以读数为心、半径 $r$ 盒外的条件均值。存在 $\delta>0$，在 $1\le r\le R$ 一致有
$$
 \boxed{\begin{split}
   \|Q_r^0 D_{x,v}\|_\infty &\le C r^{-3/4-\delta},\\
   \|Q_r^0 E_x\|_\infty &\le C g_r r^{-\delta},\\
   \|Q_r^0\sigma_x\|_\infty&\le C g_r .
 \end{split}}                                                       \tag{5}
$$
特别即使 $t_*^2 R^3p_R$ 发散也成立。末行直接用全正壁。对原临界律，首行可用更强的 $C g_r/r$，由[差分 (1)][df]。中行在原格由磁首项给出，记原来的增益为 $\delta_1>0$。

先证首行。临界条件均值记 $Q_s$，把 $D_{x,v}$ 从固定小盒到 $r$ 逐二幂写成条件差与末端，$F_s=Q_s D_{x,v}-Q_{2s}D_{x,v}$，首项含裸读数。$F_s$ 满足 $\|F_s\|_\infty\lesssim s^{-1-\alpha}$，$Q_{2s}F_s=0$。改动盒内和出盒作用最大的对数变化为 $C t_*^2 s^3$。所以当 $2s\le r$，
$$
     \|Q_r^0 F_s\|_\infty\lesssim
          s^{-1-\alpha}\min(1,t_*^2s^3).
$$
此式在最后一层仍成立，因可先给定 $2s$ 盒外。到 $s\asymp r$ 停。二幂和至多为
$$
  C\big(r^{-1-\alpha}+t_*^{2(1+\alpha)/3}\big)
       \le C r^{-3/4-\delta}.
$$
末步用 $t_*\lesssim R^{-1+\beta/3}$，$(1-\beta/3)2(1+\alpha)/3>3/4$。首行有意只取足够控制**两枚独立副本偶极之积**的指数。单枚需要更强指数时，将另用未改动的临界底律。

中行需保留整个 $g_r$。取 $s\asymp r^{1/4}$。同样比较小盒给
$$
       \|Q_s^0 E_x\|_\infty\le C(g_s s^{-\delta_1}+t_*^2s^3).
$$
再用[随机磁场第 1 节][rf]的赔率比较。在任意只减键的格中，支撑半径 $2s$ 的翻号奇读数 $U$ 在 $r\ge C s$ 外预测有界于 $C(g_r/g_s)\|U\|_\infty$。这里取零外场，所用接线臂由补回原临界图上盖。对 $Q_s^0 E_x$ 用它，这仍是奇读数，且只读外沿。因 $t_*^2s^3/g_s\lesssim r^{-3/2+(3+\beta)/4}$，即得 (5)。

## 5　任意大体积的误差

对平移变量 $Y_x$ 的任意实表 $a_x$，令 $\|a\|_p$ 为计数测度范数。零场底律允许不齐次，副本独立。以下估计对任意有限支撑成立。若 $\|Q_s^0 Y_x\|_\infty\le b_s$ 对 $1\le s\le R$ 成立，且读数在固定小盒一致有界，首个 $b_1$ 增大至足够常数，则
$$
 \log E_{\mu}\exp\{\textstyle\sum_x a_xY_x\}
 \le C b_{\lfloor R\rfloor}\|a\|_1+
       C\|a\|_2^2\left(\sum_{s\le R}^{\rm dyadic}s^{3/2} b_s\right)^2 .      \tag{6}
$$
右边按本文所用的固定倍率可比上盖读。证明与[三条格线 (5)](trilinear.md)同，将各点条件差逐层求和，末端直接取无穷范数。一层内分成 $O(s^3)$ 色，每色内给定互离的盒的共同外部后条件独立、条件均值零。逐色的次高斯范数按权的二次范数相加，再对颜色作 Cauchy 即得。独立副本采用同步盒。对未减键的底律，单枚 $Y_x=D_{x,v}$ 可取 $b_s=C s^{-1-\alpha}$ 并令 $R\to\infty$，得特别重要的一式
$$
   \log E_{\rm crit}\exp\{\textstyle\sum_{x,v}a_{x,v}D_{x,v}\}
                              \le C\sum_{x,v} a_{x,v}^2.                 \tag{7}
$$

给出 (3) 可直接使用的形式。设 $\sum u_x^j\le C_j V_0 t_*^j$ 对 $j=1,2,\ldots,6$ 成立，$u_x\le C t_*$，$V_0$ 是受作用的体积尺度。用 $\mathcal E$ 表 (3) 在各站求和减去 $\Gamma\sum_{x,a}t_{x,a}^3\sigma_x^a$。对单副本或双副本，存在 $\rho>0$，
$$
 \boxed{\quad
 \log E_{\mu^{\otimes k}}\exp\{b\operatorname{Re}(e^{i\theta}\mathcal E)\}
      \le C(|b|+b^2)R^{-\rho} V_0/R^3,\qquad b\in\mathbb R .\quad}   \tag{8}
$$
事实上二次交叉项按独立性可取 $b_s=C s^{-3/2-2\delta}$。其线性费用除以 $V_0/R^3$ 后为 $O(R^3t_*^2R^{-3/2-2\delta})$，二次费用为 $O(R^3t_*^4)$。两者都小一个严格幂，因为 $\beta<3/4$。两个三次余项分别用 (5) 中行及 $s^{-3/4-\delta}\lesssim g_s s^{-\delta}$，可取 $b_s=C g_s s^{-\delta}$。减小 $\delta$ 后二幂和 $\lesssim R^{3/2}g_R R^{-\delta}$，故线性、二次费用分别省 $R^{-\delta},R^{-2\delta}$。四阶余量用 $R^3t_*^4\lesssim R^{-1+4\beta/3}$。有限个项再用 Hölder 合并。对主项及附加磁场 $h_x$ 满足 $\|h\|_1\lesssim V_0/M_R,\ \|h\|_2^2\lesssim V_0/M_R^2$，取 $b_s=Cg_s$，得 (8) 去掉 $R^{-\rho}$ 的版本。绝对可和表由截断得到。

这里有两个有用的读法。

* $V_0\asymp R^3$ 时，$e^{\mathcal E}-1$ 的每个固定有限阶范数均为 $O(R^{-\rho/2})$。对实部、虚部分别将 (8) 中的 $b$ 取到 $\pm R^{\rho/2}$ 先得矩，再用 $|e^z-1|\le |z|e^{|z|}$。
* $V_0/R^3$ 任意大时，对相对熵 $\le C V_0/R^3$ 的任意新律，$\mathcal E$ 的平均绝对值至多 $C R^{-\rho/2} V_0/R^3$，若 $V_0\ge R^3$。直接对两个分量和两号用指数熵不等式，或将其绝对值的指数用两号之和控制。这个体积一致性使淬火比较可以先取热力学极限。

[sign]: ../../20261213-single-source-dynamics/work/sign.md
[df]: ../../20261213-single-source-dynamics/work/difference.md
[rf]: ../../20261213-single-source-dynamics/work/randomfield.md
[in]: ../../20261212-ising-cft-independent/input.md
[db]: https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/RESULT.out.md
