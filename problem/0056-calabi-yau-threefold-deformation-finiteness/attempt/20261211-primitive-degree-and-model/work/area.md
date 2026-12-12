# 非例外素除子面积下界和第二 Chern 数

本次推导，atlas-56。已作同端独立纸面复核，未外部审定。设 $X$ 为[题定光滑三维簇](../../../problem.md)，$\pi:X\to Z$ 为实际 crepant 收缩，$Z$ 正规射影、Gorenstein canonical，$K_Z\sim0$。假设 $Z$ **没有到低维正维底的纤维化**，包括全部[收缩终点](terminal.md)。因而也适用于 $X$ 没有这种纤维化的情形。对任意 ample 有理 Cartier 类 $D$ 置
$$
        H=\pi^*D,\qquad d=H^3,\qquad k=d^{1/3},\qquad
        l=\min_{P\subset Z\ {\rm Weil\ 素除子}} D^2P,\qquad
        \Lambda=l/k^2 .
$$
$\Lambda$ 是按体积一归一化后最小的非例外素除子面积。它在缩放下不变。

**定理。** 存在绝对常数 $\Lambda_0,C$。若 $\Lambda\ge\Lambda_0$，则
$$
 \boxed{\quad
         \widehat c_2(T_Z)D\le C k,\qquad
         \sum_\Gamma r_\Gamma D\Gamma\le C k,\qquad
         c_2(X)H\le C k .\quad}                               \tag{1}
$$
$\Gamma$ 为所有奇异曲线分支，$r_\Gamma$ 为一般横截的 ADE 秩。允许非 $\mathbf Q$-factorial，允许秩大于一。即使把 $D$ 乘以任意正有理数，假设及结论仍然等价。

## 只排除纤维化即可

[覆盖属界与局部正性](moving.md#euler-特征及覆盖曲线)中，终点假设只用于排除[判别式张量的例外情形](leaf.md#排除全部零点均为例外)。该处的论证实际上给 $Z$ 上到低维底的纤维化。为核对半丰沛性而不调用数值半丰沛性，沿用该文的 $A_0,W,L$。设 $A_0$ 的作用轨道映射为 $a_w:A_0\to W$。其拉回线丛 $a_w^*L$ 的次数为与 $w$ 无关的正整数 $m$。故
$$
         W\longrightarrow\operatorname{Pic}^m(A_0),\qquad
                      w\longmapsto [a_w^*L]
$$
为态射，且沿每个 $A_0$ 轨道的参数变化是平移作用在次数 $m$ 的线丛上。识别右边为椭圆曲线后，该复合是乘 $\pm m$ 加常数。取任一纤维 $S$，则 $A_0\times S\to W$ 为有限 étale 覆盖。事实上这是将上述态射按相应乘法同源映射换底得到的空间，反向用逆平移。覆盖的群为该同源的核，商去第一因子后得 $W\to S/A_0[m]$，其纤维恰为轨道。$S$ 可不连通。有限准 étale 覆盖 $W\to Z$ 的群正规化 $A_0$，故保持轨道纤维，在该商上诱导正则作用。可由上述有限 étale 乘积图，或先限制到 $S$ 再对有限群求商验证。再次取有限商，得到 $Z$ 到射影曲面的态射，必要时取 Stein 分解。矛盾。

所以[该局部正性结论](moving.md#euler-特征及覆盖曲线)在上述较弱假设下仍给出 $\varepsilon(D;x)\gtrsim k\min\{1,\Lambda^2\}$。取 $\Lambda_0$ 充分大，在[奇异情形的结式估计](terminal.md#判据在奇异三维簇上的版本)中可令 $s$ 为绝对常数乘 $k$，且每个素除子满足其严格次数条件。这给 (1) 第一式，还给[商图上曲线斜率界](ade.md#各素除子的二次型上界)，其中该文的 $M=O(1/k)$，在光滑处的高消失阶像至多一维。这些推导只用有理 Cartier 极化和面积假设。

## 用一般截面处理非 Cartier 的素分量

记 $B=\sum_\Gamma r_\Gamma D\Gamma$。对任一 Weil 素除子 $P$，置 $n=D^2P/d\ge\Lambda/k$。在 $X$ 上取严格变换 $P_X$。在一般充分高倍数 $mD$ 的曲面及其极小解消上，按[横截计算](ade.md#横截交数)定义向量
$$
       s_\Gamma=(P_X F_i)_i,\qquad b_\Gamma=C_\Gamma^{-1}s_\Gamma,\qquad
       \mathcal E(P)=\sum_\Gamma b_\Gamma^t C_\Gamma b_\Gamma\,D\Gamma .
$$
其中 $F_i$ 是一个横截上的例外曲线，$C_\Gamma$ 是正定 Cartan 矩阵。记号 $P_X F_i$ 指除子与曲线之交。定义在一般点，标记可有单值群，所有求和的二次型均不变。定义对有效 Weil 除子按分量线性给出 $b_\Gamma$，再取二次型，不要求每个分量在 $Z$ 上能单独拉回。对于 Cartier 除子，它与原有的拉回系数定义相合。

在这张曲面上给 $P_X$ 的限制加上系数为 $b_\Gamma$ 的例外曲线后，所得类对每个 $F_i$ 正交，其平方为 $m(HP_X^2+\mathcal E(P))$。与 $H$ 的交为 $mnd$，而 $H$ 在曲面上平方为 $md$。故由曲面 Hodge 指标
$$
                       HP_X^2+\mathcal E(P)\le n^2d .          \tag{2}
$$
与 $\mathbf Q$-factorial 秩一情形相比，这里只需不等式。再由[商图上的外微分、导子伴随和 Cartan 估计](ade.md#各素除子的二次型上界)，
$$
       -HP_X^2\le 2M nd+\sum_{\Gamma,i}s_{\Gamma,i}D\Gamma
               \le 2Mnd+\tfrac12\mathcal E(P)+\tfrac52 B .
$$
因 $n\ge\Lambda/k$，得到 $\mathcal E(P)\le C_1(n^2d+B)$。若 $V$ 为有效整 Weil 除子，$D^2V=u d$，其素分量按重数计至多 $u k/\Lambda$ 项。应用二次型平方根的三角不等式，得
$$
                 \mathcal E(V)\le C_2 u^2(d+k^2 B/\Lambda^2).
                                                                    \tag{3}
$$

最后用[不变 Taylor 系数和单点行列式](ade.md#三维行列式沿一般商轴的消失)。取充分可除的 $a$，在 $aD$ 上作 $j$ 阶全 jet 的非零行列式，$j\asymp ak$，得 $V\sim a\binom{j+3}3 D$。该文的局部式 (8) 只使用 $V$ 自身 Cartier，给出 $\mathcal E(V)\gtrsim j^8 B$。代入 (3)，
$$
                       k^2 B\le C_3(d+k^2 B/\Lambda^2).
$$
在选择 $\Lambda_0\ge1$ 充分大后便可吸收右侧第二项，得 $B\lesssim k$。[曲面 Euler 数的比较](ade.md#chern-数的比较)给出 $c_2(X)H-\widehat c_2(T_Z)D\le2B$。这完成 (1)。

证明没有把奇异曲线的次数和秩分别视为有界。也没有控制所有可能的 $D$，例如固定一个小面积非例外素除子就可能破坏 $\Lambda$ 条件。
