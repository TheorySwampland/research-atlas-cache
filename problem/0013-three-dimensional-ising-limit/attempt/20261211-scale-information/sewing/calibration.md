# 同号微调、变号方差与单位误差

ising-04，Lacia。沿用[配分比 (1)–(10)](comparison.md)的原格表、量词和候选输入。本页给出比较判据所容许的一维优化，也给一个在实际模型中发生的失效情形。所需的未解项仍是相同模板、相同单位时的上盖。

## 两类使用不同的单位

保留全部几何、$t_\lambda$ 和非负模板的分配。对某 $c>0$，在[配分比稿 (4)](comparison.md)的第二类小胞中，把背景 $Q_i(f_i^+-f_i^-)$ 乘 $c$。第一类和整个线性探针 $Y$ 均不动，记新背景为 $T(c)$。这等于把第二类的信号单位乘 $c$，同时将其相对微调量除以 $c$。记
$$
          P_{R,S}(c)=\log\frac{E\exp(T(c)+Y)}{E\exp T(c)} .
$$
若 $c$ 局限在任意紧区间 $I\Subset(0,\infty)$，沿
$$
       R,S\to\infty,\quad R\le S,\qquad
       X_R\Rightarrow Z_1,\quad X_S\Rightarrow Z_2,\quad
       X_{S^2}\Rightarrow X,\quad c\to c_*
$$
有
$$
 \boxed{\quad
 \begin{aligned}
      P_{R,S}(c)&\longrightarrow \log E_X \exp X(w_*),\\
      \operatorname{Var}_{T(c)} Y&\longrightarrow E_X X(w_*)^2,\\
      w_*|_{B_j}&=d_{Z_1}(f_j)-d_{c_* Z_2}(f_j),
                                 \qquad w_*|_{B^c}=0 .
 \end{aligned}\quad}                                                \tag{1}
$$
确实，原格比较中第二类的单胞静态导数换为 $DL_{Z_2}(c_* f_j)[f_j]$，单胞上盖对 $I$ 一致。按[磁荷单位换元](../../20261211-tangent-uniqueness/transport/charge.md)，$L_{c Z}(f)=c^{-1}L_Z(c f)$，故这个导数恰是 $d_{c_* Z_2}(f_j)$。其余估计和[定量分离 (6)](comparison.md#窗的比较)不变。该推导只用已证的局部比较及全格紧性，不用 C。

## 排除错误单位

对任意 $\delta>0$，若 $I_\delta=\{c\in I:|c-1|\ge\delta\}$ 非空，则
$$
 \boxed{\quad
       \liminf_{R\to\infty}\inf_{\substack{S\ge R\\c\in I_\delta}}
                 \min\big(P_{R,S}(c),\,\operatorname{Var}_{T(c)}Y\big)>0 .
       \quad}                                                       \tag{2}
$$
若不然，沿一列使其中一项的极限非正。抽取 (1) 的联合子列，两个极限都非负，因此按[定量分离](comparison.md)有 $d_{Z_1}(f_j)=d_{c_*Z_2}(f_j)$ 对全表成立。实轴解析延拓、非负窗逼近和远磁荷恢复给 $Z_1\overset{\rm law}=c_* Z_2$。在高斯体参考窗上的两个方差原本都是一，故 $c_*=1$，与 $c_*\in I_\delta$ 矛盾。这里严格正下盖允许依赖 $\delta$。

若 $1\in I$，从而也有
$$
      \text{Comparator C}\quad\Longleftrightarrow\quad
          \limsup_{\substack{R\to\infty\\ S\ge R}}\;
                      \inf_{c\in I}P_{R,S}(c)\le0 .               \tag{3}
$$
一边只取 $c=1$。反向若有两枚不同的切线，取实现它们的联合半径对。各对再取使左述下确界误差趋零的 $c$，抽出 (1) 的联合极限。两条切线必须相差 $c_*$，高斯方差再强制 $c_*=1$，矛盾。同样可将 $P_{R,S}(c)$ 换成 $\operatorname{Var}_{T(c)}Y$。

## 同一半径上的反例

固定 $R=S$ 和任意 $c\ne1$。两类都在同一张原格读相同局部半径的同一份非负模板，只有背景的第二类振幅改动。此时仍有
$$
 \begin{aligned}
               E Y^2&\longrightarrow0,\\
        \sum_i\big(t_{\lambda_i}/c_{\lambda_i}'\big)^2
                 &\longrightarrow0,\qquad c_1'=1,\quad c_2'=c .
 \end{aligned}
$$
前者因 $Y$ 完全没有改变，后者是各处相对微调量的平方和。$T(c)+Y$ 与 $T(c)$ 在每一站同号，而且逐站系数的相对变化一致趋零。但 (2) 给出带权方差和配分对数差两者的严格正下盖。这是相同半径、相同模板下的真实反例。即使把 $|c-1|$ 选成任意小的固定正数仍然成立。

因此只用零场方差、小胞相对变化的平方和或同号性质，不能补上[配分比稿 (1)](comparison.md)的上盖。需要保留两类都按各自的真实标准差校准这一条。这里没有反驳校准后的判据。
