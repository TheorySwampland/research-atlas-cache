# 两份同形窗和一枚固定相位系数

采用[峰形 (1)–(4)](profile.md)与[固定盒分裂 (1)](fragment.md)的候选前提。以下判据消掉两窗的相对剂量，不需要寻找不同形状的根比。只在两场比较时允许使用各自的轴二点作单位。

## 同形窗

取非零光滑紧支正体窗 $v$，$Z$ 为实际磁切线，$K_Z(R)$ 为轴二点。令 $v'$ 为 $v$ 关于 $x_1=R/2$ 的镜像。固定 $\lambda>0$，例如一。记
$$
 \begin{aligned}
       \theta&=\pi/2-\lambda\sqrt{K_Z(R)},\qquad z=s e^{\mathrm i\theta},\\
       I_{Z,R}(v)&=\int_0^\infty
             \left[2\Re Q_Z(z v)
                     -Q_Z(\bar z v+z v')\right]\frac{ds}{s^2}.
 \end{aligned}                                                      \tag{1}
$$
只用 $R$ 足够大使 $0<\theta<\pi/2$。镜像和翻号对称使第二项为实，$\Re z>0$ 保证其配分非零。事实上分母为镜像共轭指数权的反射内积。两端的分母和分子都由非负窗上的磁荷与配分延拓而来。在[峰形稿](profile.md)取 $g$ 为 $v$ 关于原点坐标面的反射，$c=p=1$。单窗两份根高度及远标权重完全相同，故
$$
 \boxed{\quad
       \lim_{R\to\infty} I_{Z,R}(v)=I_Z(v)
           =\pi\sum_i a_i(v)
              \left[1-\left(1+\frac{\alpha_i(v)^2a_i(v)^2}
                                            {4\lambda^2}\right)^{-1/2}\right].
       \quad}                                                       \tag{2}
$$
也可直接用同向平移的副本，第二项须再取实部。同一个固定盒内的全部 $v$ 满足
$$
                  c_{\lambda,D} S_Z(v)\le I_Z(v)
                                 \le C_\lambda S_Z(v),             \tag{3}
$$
只用 $\alpha_i a_i\le2 C_D$ 和括号在零端相当于 $\alpha_i^2a_i^2$。对方差一切线常数一致。$I_Z$ 和 $S_Z$ 的定义见此式和[分裂稿](fragment.md)。$I_Z(cv)=c I_Z(v)$，对共同紧支下光滑逼近连续，由固定排名及一致尾上盖得到。

## 正零类型

在固定高斯规范下，以下条件分别等价于 C。

1. 每对实际切线 $X,Y$ 和每个固定有界盒 $D$ 都有 $C_{X,Y,D}<\infty$ 使 $I_Y(v)\le C_{X,Y,D} I_X(v)$，窗支撑在 $D$ 内。
2. 对每对实际切线和任一固定非负光滑紧支概率窗 $f$，取不在支撑内的一点 $x$，以及任一列满足 $0\le h_n\in C_c^\infty(B_{1/n}(x))$，$\int h_n\le1/n$ 的窗。若 $I_X(f+h_n)\to0$，则 $I_Y(f+h_n)\to0$。

事实上若两场不同，在[分裂稿](fragment.md)的第 $n$ 次有限构造中将整个操作放到 $B_{1/n}(x)$ 的任一小开球，并要求总质量低于 $1/n$。以前各次构造不累积。按 (3) 立即违反两项条件。若需预先指定 $x$，可共同平移基准窗避开该点。只读同一枚 $\lambda$。

## 纯原格版本

对正实格宽分母 $r$，以格胞质量作站权，定义
$$
 Q_r(w)=u_r^{-1}\ell(\exp X_r(w))/E_{\rm prob}\exp X_r(w)
$$
及格站二点密度 $K_r(R)$，$u_r$ 为格胞自旋乘子。这里 $\ell$ 是原格远端泛函。对 (1) 的第二项取实部，镜像窗 $v'$ 仍按连续位置格胞化，不要求刚好关于原格坐标镜。记所得数为 $I_{r,R}(v)$。在每个固定充分大的 $R$，沿 $X_r\Rightarrow Z$ 有 $I_{r,R}(v)\to I_{Z,R}(v)$。实部角度离两端有固定余量，紧剂量用正实部正规族，低端用指数矩抵消一次项，高端用[反向转动 (3)](curve.md#一变元正实部表示)的单个角度上盖和固定盒磁荷上盖。实幅度的相位整体相反不影响实部。

定义
$$
     I_-(v)=\liminf_{R\to\infty}\liminf_{r\to\infty} I_{r,R}(v),
          \qquad
     I_+(v)=\limsup_{R\to\infty}\limsup_{r\to\infty} I_{r,R}(v).
$$
对每个固定窗，若只有一条归一切线，则两者相等且严格正。若有两条不同归一切线，则下列式子右边必失效，
$$
 \boxed{\qquad
   \mathrm C\quad\Longleftrightarrow\quad
           \forall D\ \exists C_D<\infty\quad
              I_+(v)\le C_D I_-(v)
             \quad(v\ge0,\ \operatorname{supp}v\subset D).
       \qquad}                                                      \tag{4}
$$
确实逐窗有 $I_-(v)\le I_X(v),\ I_+(v)\ge I_Y(v)$。即使用两份 $R\to\infty$ 的任意事先指定无穷子列，反证也一样。沿用[全量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。可把 $v$ 限制为每个紧支概率窗均能由其在某共同紧支下作光滑逼近的可数表，理由是先将 (4) 右侧传到固定两场再逼近，无需原格上下极限自身的连续性。这里所需的有限常数比较尚未取得。
