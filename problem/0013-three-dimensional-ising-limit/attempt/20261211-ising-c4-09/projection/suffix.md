# 把移动距离按阈值积分，得到任意位置权的首根曲率下盖

Lacia，ising-max-09。候选。接 04 [阈值平移 (4)–(6)](../../20261211-scale-information/contact/offset.md)、[变分 (3)–(4)](../../20261211-scale-information/contact/variance.md)、[实底角 (4)](../../20261211-scale-information/contact/ratio.md)（2a6f0934），01 [有限图实角单根](../../20261211-c4-01-dilation-order/angle/tube.md)（3c2ec9c0）。下文不对无穷谱的逐根二阶导数直接求和。任意位置权只需要一次两变量表示，不要求各格同时用一张矩阵。

## 位置差的平方

实际临界磁切线正单位，$v\ge0$ 为有界紧支底表，$F(v)<1$，$b\ge0$ 为非空有界紧支方向。写 $\lambda=\lambda_1^v(b)=R_v(b)^{-1}$，设首次碰根横截，$\pi(g)=D_{gb}\log\lambda$ 是位置概率的一次读数，$D$ 对方向 $b$ 本身求导，底表不动。对实有界可测 $g$，记
$$
       V=\pi(g^2)-\pi(g)^2,\qquad
                    C=D^2_{gb}\lambda/\lambda .
$$
则
$$
 \boxed{\begin{aligned}
   \mathcal K_v(b;g)
       &:=\Gamma_{b,bg^2}(v)-\Gamma_{bg,bg}(v)\\
       &=\tfrac12\iint(g(i)-g(j))^2\Gamma_{ij}(v)\,db(i)db(j)\\
       &\ge\lambda^2(V-C).
 \end{aligned}}                                                    \tag{1}
$$
特别是方差较大而曲率较小时，严格正的协方差量必须由不同读数的位置间支付。式 (1) 不读其它根数、隙、方向的正上界或负倒根分布。原点底表允许再加负侧第一项，在该处上下两侧相同故右边可乘二。

## 有限谱的末段

先用有限连通图。以 $N$ 为偶数，以 $\prod_i(1+\mathrm i s b_i\sigma_i/N)^N$ 乘 $e^{\mathrm iX(v)}$ 后取期望，除以 $M(v)$。每个非零份可另分标签。正负根全实，用正切实角 $v_i+N\arctan(s b_i/N)$ 及所引实角单根给各根单纯。最高次项非零，因为每份指数均偶且 $M(v)\ne0$。在负侧同时反转所有角，即在 $-v$ 上读同一正方向。以下在其中一侧按正倒根 $\lambda_1>\dots>\lambda_m>0$ 记 $V_i,C_i$，空表略去。

给定 $c>0$ 不在根表上，$k=\#\{i:\lambda_i>c\}$。按 04 的平移多项式，以 $1+t g$ 改各位置的剂量。移动后的距离 $\mu_i(t)$ 在 $t=0$ 为 $\lambda_i-c$，在该点
$$
          \mu_i''(0)=
             \frac{(\lambda_i-c)^2}{\lambda_i} C_i
                    -\frac{2c(\lambda_i-c)}{\lambda_i} V_i.
                                                                    \tag{2}
$$
这是所引变分 (3)。有限多项式中每一份近似方向都按同一比例变，公式原样成立。$g$ 有负值时可先加常数，在零点式 (2) 的 $V_i,C_i$ 都不变。实底角只把各站活动量乘上单位模因子，多项式稳定性和压缩证明不动；不要求其正负根互为反数。

按阈值平移 (4) 的前一行，任取 $j\le k$，$\sum_{i=j}^k\mu_i''(0)\le0$。当 $j>k$ 将空和作零。固定 $j$，以 $c^{p-2}dc$ 在整个正半轴积分，$p>1$。每枚 $\lambda_i$ 只在 $0<c<\lambda_i$ 出现，由
$$
 \begin{aligned}
 \int_0^\lambda \frac{(\lambda-c)^2}{\lambda}c^{p-2}dc
      &=\frac{2\lambda^p}{(p-1)p(p+1)},\\
 \int_0^\lambda \frac{2c(\lambda-c)}{\lambda}c^{p-2}dc
      &=\frac{2\lambda^p}{p(p+1)}
 \end{aligned}
$$
得到
$$
           \boxed{\qquad
              \sum_{i\ge j}\lambda_i^p
                              [(p-1)V_i-C_i]\ge0 .
                      \qquad}                                     \tag{3}
$$
这一步在正负两侧各自成立，符号取倒根模。$j$ 为一枚预定排名，**不是**逐个 $c$ 任意删一批排名。特别正侧去掉第一枚，负侧全留，剩余总和非负。

## 对应的整函数读数

对偶整数 $p\ge2$，设 $S_p$ 为正负两侧倒根模的 $p$ 次和。有限表上直接两次微分，
$$
 \frac{D_{bg^2}S_p}{p}
        -\frac{D^2_{bg} S_p}{p(p-1)}
          =\sum_{\text{两侧},i} \lambda_i^p
                                \left[V_i-\frac{C_i}{p-1}\right].
                                                                    \tag{4}
$$
因为一次导数读 $\pi_i(g^2)$，二次导数中出现 $\pi_i(g)^2$ 和 $C_i/(p-1)$。于是 (4) 左边下盖正侧第一枚，也可分别保留两侧任意给定前缀。$S_p$ 本身是负对数配分在 $s=0$ 的 $s^p$ 系数乘 $p$。先逐行取 $N\to\infty$，再按[实底角二元稿](../../20261211-scale-information/contact/pencil.md)（227ae59a）中的带导数传递至切线，左边只读根前的固定导数。右边若只留正侧第一枚，横截、局部整函数带导数收敛即可。若另留其它固定前缀，须要求所保留的根逐枚单纯且极限中存在。对 $p=2$ 有限正切近似中的同站二次校正也可直接在 (4) 左边相消，因为它在剂量中是对角二次型。切线 $S_2=\Gamma_{bb}(v)$，故得 (1)。

在实际体窗上 (4) 左边还有一种读法。以 $-D^p\log M(v)$ 的正核乘 $db^{\otimes p}$ 再除以 $(p-1)!$，记这份未归一权为 $\mathcal C_p$。取同一项中两枚不同的插槽 $i,j$，则
$$
             \tfrac12\int(g(i)-g(j))^2\,d\mathcal C_p
                        \ \ge\ \lambda^p
                                   \left[V-\frac{C}{p-1}\right].
                                                                    \tag{5}
$$
此处 $p$ 为偶数。给标签的两个位置非空也不要求宏观分离。未把全体排名的二阶型在移到切线后宣称绝对可和。
