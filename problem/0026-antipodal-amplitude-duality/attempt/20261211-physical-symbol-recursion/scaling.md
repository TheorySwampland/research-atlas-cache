# 从双标度谱读多 Regge 边界的任意次变分

本节在 [第一幂稿](middle.md) 的九字母和欧氏软端前提下工作。写 $x,y,z$ 为振幅交比，取 $x,z\to0,\ y\to1$ 的多 Regge 领先幂，记为 $\mathcal P$。本节的对象为
$$
 \mathcal P\,B[\lambda_y^k],\qquad k\ge0,
 \qquad B=\mathcal S_{2L}\widetilde A_6^{(L)} .
\tag{1}
$$
每次 $\lambda_y$ 读最左的 $[y]$。在实线限制后，其效果与面内连续 $k$ 次半圈的最高变分一致，见 [判别式面绕行](winding.md)。**从一个物理割的数值一般不能分离出 (1)**。例如三次变分与一次变分的正权周期修正能进入同一物理虚部。这里改从双标度欧氏谱出发。

[Drummond、Papathanasiou](https://arxiv.org/pdf/1507.08982v1) 曾对一个物理圈从双标度到多 Regge 作单值恢复，并观察多粒子不贡献。本节把所需的几何变换用于任意 $k$。随后 [Barnes 留数](sieve.md) 会处理全部同号态与不同的绕行次数。

## 单值完成所需的槽条件

写 $\omega_i$ 为第一幂稿的奇字母对偶，$\chi_i=\lambda_i+\omega_i$。由 [交错二体展开](pentagon.md) 与 [两种片上的收缩](middle.md)，
$$
 B[\lambda_y^j\omega_i]=0\qquad(i=x,y,z,\ j\ge0).
\tag{2}
$$
确实可对每个 $i\ne y$ 把 $i,y$ 取为同时小的两个交比，第三个近一。对 $i=y$ 可任选另一小交比。此性质适用于保留一圈转换的有限比率，因为它的整个欧氏局部轨道也满足同一展开。由归纳，$B[\lambda_y^j]=B[\chi_y^j]$。这一步仅在最前面一整串使用。

在 [第一幂稿 (2)](middle.md) 的变量 $L_*=\tfrac12\log(xz)$ 和两份横向字母
$$
 U=-\log(1+W),\quad B_0=\log W-\log(1+W),\qquad
 U',B_0'\ \text{同理}
$$
中，投影后的张量分成独立的 $L_*$ 与两份 HPL 的 shuffle 乘积。可积性直接要求不同因子的相邻字母交换。最左删去 $U$ 与 $U'$ 的差，以及删去 $B_0$ 与 $B_0'$ 的差，分别只读奇字母，故 (2) 使它们为零。因而 (1) 被全纯部分唯一确定。这里选有撇一份为保留变量，将不带撇的字母全送零。指定 $L_*$ 不动。对反序结果，这个唯一完成为
$$
 \mathcal C_2(F)=\sum_{r,s} F_{rs}\,
     r(W')\shuffle\operatorname{rev}s(W).
\tag{3}
$$
一个证明是反序后两份同名字母的最右收缩相等，将第二份末字母逐个移到第一份，便只剩指定的全纯数据。对实线 $W=W'=A$ 记此操作为 $\mathcal C$。完成保持 shuffle 乘法。尤其 $\log W'$ 的全纯输入完成为 $\log W+\log W'$。这里只证明最高张量的删字性质，并不需要高次变分的完整实函数为单值多对数。

## 欧氏双标度与字母交换

用六点 OPE 变量 $T=e^{-\widehat\tau},\,S=e^{\widehat\sigma},\,F=e^{i\varphi}$，适当置换交比，使
$$
 x=\frac{T^2}{1+T^2},\qquad
 y=\frac1{1+(S+TF)(S+T/F)},\qquad
 z=\frac{S^2 y}{1+T^2}.
$$
先取 $T\to0$，保持 $X=TSF,\ Y=TF/S$ 为独立正数并保留 $\log T$。记此投影为 $\mathcal D$。令 $D=X+Y+XY$，有
$$
 x\sim T^2,\qquad y\sim Y/D,\qquad
 z\sim X/D,\qquad 1-y-z\sim XY/D.
$$
取 $r_+\to0,\ r_-\to y+z-1$ 的片。由乘积公式可读出三个奇字母的主项
$$
 Y_x\sim x\frac{(1-y)(1-z)}{(1-y-z)^2},\qquad
 Y_y\sim\frac y{1-z},\qquad Y_z\sim\frac z{1-y}.
\tag{4}
$$
这里 $Y_i$ 的下标表示奇字母，与无下标的坐标 $Y$ 分开。

在这套双标度字母上，固定 $Y$ 令 $X\to\infty$。其中 $y$ 有简单零，$z\to1/(1+Y)$，$x$ 的切向主项不变。由 (4) 只有 $Y_y$ 还有一个简单零。因此这个除子的赋值在 $\mathcal D$ 前正好是 $\chi_y$。记 $\Lambda$ 为此赋值的最左删字，得到
$$
 \Lambda^k\mathcal D B=\mathcal D(B[\lambda_y^k]).
\tag{5}
$$
在函数上 $\Lambda$ 的代表是对局部 $\log X$ **多项式**取负偏导再沿原路返回。普通的 $X^{-j}$ 不参与微分。这是局部幺幂单圈的对数除以 $2\pi i$，没有把 Euler 导数当作不连续性。

回到双标度正室，保持 $Y$，现在令 $X\to0$，保留 $\log X,\log T$。定义
$$
 W'=Y,\qquad \log W=2\log T-\log X,\qquad
 L_*=\log T+\tfrac12\log(X/Y).
\tag{6}
$$
则字母结果与先取 $\mathcal P$ 再令 $W\to0$ 完全相同，包含 $\log W$。例如 $z\sim X/Y,\ 1-y\sim X(1+Y)/Y$，$Y_x\sim W(1+Y)/Y$，$Y_z\sim1/(1+Y)$，$Y_y\sim1$。这就逐槽验证了有序极限的交换。不要求完整两参数渐近级数在两条任意路径上相同。全纯部分只需再置 $\log W=0$，也就是计算完 (5) 的两次边界操作后作
$$
 \log X=L_*+\tfrac12\ell,\quad
 \log T=\tfrac12 L_*+\tfrac14\ell,\quad
 \log S=\tfrac12 L_*-\tfrac14\ell,\quad \ell=\log Y.
\tag{7}
$$
这些是对保留的形式对数作代换，不是令实际 $T^2=X$ 后再取双标度。

## 谱输入与转换

取 $q=g^2$。采用 [Drummond、Papathanasiou §2.2](https://arxiv.org/pdf/1507.08982v1) 的双标度 OPE，含真空的 $\mathcal W_6$ 在该极限由全部同号胶子束缚态给出。使用 [Barnes 稿 (1)–(5)](barnes.md)，其中每个正荷再乘 $F^{a_i}$，即用本节 $X,Y$ 取代该稿同名字母。异常传播中的 $\log T,\log S$ 仍是本节 OPE 变量。任一阶只用 $n^2\le L$ 的粒子数 $n$。这条物理输入只需在正室一个开集上成立。也可用固定 $S$ 的逐扭度输入得到同一公式，理由如下。

在九字母假设下，令 $t=TF,\ t'=T/F$，交比为 $tt'/(1+tt')$、$1/(1+(S+t)(S+t'))$、两者给出的 $z$。取 $S>0$ 一般。Gram 平方根正比于 $t-t'$，比例是正则单位。直接代入，奇字母及其倒数在 $t=t'=0$ 邻域均为 $t,t'$ 的单项式乘单位。例如 $r_\pm=-St^{(\prime)} y/(1+tt')$，$x-r_\pm=t^{(\prime)}$ 乘单位，其余两组在原点非零。故纯迭代积分有收敛的非负双幂对数展开。欧氏片在一般 $t=0$ 或 $t'=0$ 只沿这些轴有对数，固定 $T$ 的实角一圈没有单值性变化。沿 $t=T e^{i\varphi},t'=T e^{-i\varphi}$ 用逐扭度 OPE 匹配，每个次数的有限 Fourier 模式唯一，因而 $t'^0$ 正是扭度等于总正荷的部分。相同论证适用于去掉一圈有限项后的 $\mathcal W_6$，需其一圈 OPE 函数也满足这项局部展开。由 [谱收敛估计](ope.md) 和 [Barnes 表示](barnes.md)，小 $t$ 上的和给出正室延拓。这一论证并未从头证明逐扭度 OPE 与场论振幅相等。

按 [六点 OPE 归一化](https://arxiv.org/abs/1310.5735v2) 与 [题面的一圈项](https://arxiv.org/abs/2112.06243v2)，在最大符号上
$$
 \log\widetilde A_6=\log\mathcal W_6+
 q(\widetilde A_6^{(1)}-\mathcal W_6^{(1)}).
$$
对数、指数均在 shuffle 代数按圈数展开。在面外使用通常的一圈有限标量，其偶字母符号为 $\sum_i x_i\otimes(X_i-x_i)$，$X_i=[1-x_i]$。故 $\lambda_y$ 的一圈规范化尾在 (7) 为 $L_*-\ell/2-U'$，二次为 $-1$。而 [Barnes 留数](sieve.md) 给出 $\Lambda\mathcal W_6^{(1)}=-U'$，二次为零。记 $h$ 为连续收缩的指数生成参数，$B_0^{\rm edge}$ 为 $\widetilde A_6$ 的零次边界级数。由于 $\Lambda$ 是 shuffle 导子，$\mathcal W_6$ 在 $X\to0$ 时只有真空有零幂，得到
$$
 \frac{\sum_{k\ge0}\frac{h^k}{k!}
          \operatorname{hol}\mathcal P\widetilde A_6[\lambda_y^k]}
      {\operatorname{hol} B_0^{\rm edge}}
 =
 \exp\left(q\left[(L_*-\ell/2)h-h^2/2\right]\right)
 \left(1+\sum_{k\ge1}\frac{h^k}{k!}
   \operatorname{hol}\mathcal P \Lambda^k\mathcal W_6\right).
\tag{8}
$$
右边最后一项的记号指 (5)–(7) 的双标度步骤。两边在每圈、每个 $k$ 都只取长度 $2L-k$。反序后用 (3) 即可转成普通实线张量。特别地，(8) 右边的 $\ell/2$ 会变成 $\log A$，不能再丢一次二倍。
