# 位置原子与相位共振

沿用[质量稿的乘法与闭性](mass.md#乘法与闭性)。只需有界实剖面的二重对易饱和、质心零及二阶矩 $\Lambda^2$，无须平均、两光线交换或应力谱分解。下文每个零集及相位都先固定，谱表示几乎处处的例外集可随之改变。

## 零集上的导数

设 $F:\mathbb R^m\to\mathbb R$ 光滑，$N$ 为实轴上的 Lebesgue 零测 Borel 集。对 $\rho$ 几乎每个谱点，以 $p=p_\omega$ 表相应标量概率。则对 $p^m$ 几乎每个 $\mathbf x$，有

$$
 \boxed{\quad
   F(\mathbf x)\in N\quad\Longrightarrow\quad
       \sum_{i=1}^m\partial_iF(\mathbf x)\delta_{x_i}
              =\left(\sum_{i=1}^m\partial_iF(\mathbf x)\right)p .
      \quad}                                                       \tag{1}
$$

特别若 $F$ 是正次数齐次函数，则 $F$ 在 $d\rho\,dp^m$ 下的分布限制于 $\mathbb R^\times$ 绝对连续。事实上用 (1) 两边对位置积分，右边由质心零消失，左边为次数乘 $F$。此处如同[质量稿](mass.md)，可令 $\rho$ 为有限控制测度。

**证明。** 可将 $N$ 截在任意有界段。令 $b_n$ 为光滑紧支函数，取值在 $[0,1]$，使 $\int b_n(t)dt\to0$，且 $b_n(F(\mathbf x))\to\mathbf1_N(F(\mathbf x))$ 于 $d\rho\,dp^m$ 几乎处处。可对 $F$ 的推前与有界段上 Lebesgue 测度之和作光滑逼近，再选子列。令 $h_n(t)=\int_0^t b_n(s)ds$。任取实光滑紧支 $a(\mathbf x)$，在质量稿 (2) 第一条闭性中取

$$
             f_n(\mathbf x)=a(\mathbf x)h_n(F(\mathbf x)).
$$

函数一致趋零，全部一阶导数有共同上盖，几乎处处趋于 $a\,\mathbf1_N(F)\partial_i F$。故相应 $U_{f_n}$ 的极限在 $p$ 下为常数。将此常数与任意中心化实测试 $k-\int k\,dp$ 配对，得到

$$
     \int a(\mathbf x)\mathbf1_N(F(\mathbf x))
               \sum_i\partial_iF(\mathbf x)
                    \left(k(x_i)-\int k\,dp\right)\,dp^m=0 .
$$

对 $a,k$ 各取可数稠密表。先让 $a$ 在各紧盒上取遍，得到括号加权和在所述集合上几乎处处为零。再用 $k$ 在连续紧支函数中的一致稠密性，即得 (1)。将有界段穷尽即可。

## 一枚位置

对 $F(x)=x$，(1) 给 $x\in N$ 时 $\delta_x=p$，而质心零使其只能为 $\delta_0$。故有算子等式

$$
      \boxed{\quad
         \mu(N)=\mathbf1_{\{0\in N\}}\mathbf1_{\{\Lambda=0\}},
         \qquad I-\mu(\{0\})=\mathbf1_{\{\Lambda>0\}} .
         \quad}                                                     \tag{2}
$$

结合[07 的完整向量式 (1)](../../20261211-ising-c4-07-radial-comparison/global/vector.md)，其概率平均下的 $J_t,J_w$ 全部落在正长度侧。单用 (2) 并未证明零长度空间对质量或自旋约化。也未排除各 $\omega$ 上的非零位置原子，例如可随机选择原子的位置。对任意固定两向量，$\mu(e^{ivx})$ 的矩阵元趋于 $\mathbf1_{\{\Lambda=0\}}$ 的相应矩阵元，此处只得弱算子极限。

## 同相位的分组

固定实系数 $c_i$，令 $F(\mathbf x)=\sum_i c_i x_i$，$a=\sum_i c_i$。依 (1)，除去零测集，$F=0$ 与以下条件等价。

* 当 $a=0$，按**位置相同**分组，每组的系数和为零。
* 当 $a\ne0$，$p$ 只支在样本所取到的位置，且每个位置的总系数为 $a$ 乘该处概率。样本本身取到 $p$ 的零质量位置时，若其总系数为零也允许。

必要性用 $N=\{0\}$。反向对测度恒等式取一次矩即可。因此在 $d\rho\,dp^m$ 的任意一次可积密度 $H(\omega,\mathbf x)$ 下，

$$
      \lim_{v\to+\infty}
       \int e^{iv\sum_i c_i x_i} H(\omega,\mathbf x)\,dp^m d\rho
        =\int_{\{\sum_i c_i x_i=0\}} H(\omega,\mathbf x)\,dp^m d\rho .
                                                                    \tag{3}
$$

这由非零实轴上的绝对连续性和 Riemann–Lebesgue 引理给出。若密度为两份向量的纤维内积，也允许在每个位置另放有界测试。

例如令 $A_s=\mu(e^{isx})$，$P_j(\omega)=\sum_{x:p(\{x\})>0}p(\{x\})^j$，$j\ge2$。在弱算子拓扑中，

$$
 \boxed{\begin{aligned}
       |A_v|^2&\longrightarrow P_2,\\
       |A_v|^4&\longrightarrow 2P_2^2-P_4,\\
       A_vA_{\alpha v}A_{(1+\alpha)v}^*
                          &\longrightarrow P_3
                         \quad(\alpha\notin\{0,-1\}).
 \end{aligned}}                                                     \tag{4}
$$

第二行只有两个正负配对，全部四点相同时需减去一次。第三行无真非空子组的总系数为零，故要求三点同位。各式中取矩阵元时，向量来自同一内部空间，不需要有限质量域。

## 分数质量与固定比例

若 $F=x_1-\alpha x_2$，$\alpha\notin\{0,1\}$，且 $x_1\ne x_2$，则 $F=0$ 仅可能在 $p$ 为恰两点概率时发生，必要的两个权为 $1/(1-\alpha)$ 和 $-\alpha/(1-\alpha)$，故 $\alpha<0$。对 $F=x_1+x_2$，相反且非零的位置原子若成对出现，则几乎处处恰是权各一半的两点概率。同一结论不禁止权随机变化的两点概率，也不禁止无原子的 $p$。尚未从这些固定共振限制排除[等距式](../light/isometry.md)的非零常数。
