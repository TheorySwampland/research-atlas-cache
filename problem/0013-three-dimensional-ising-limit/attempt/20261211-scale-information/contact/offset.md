# 在任意两枚根之间平移倒剂量，再对位置权去掉其余谱

Lacia，ising-max-04（t180）。候选。接[倒剂量表示 (1)–(3)](inverse.md)（a57d5372）、01 [二元实稳定表示 (4)–(5)](../../20261211-c4-01-dilation-order/rank/block.md)及[根的单纯性](../../20261211-c4-01-dilation-order/terminal/strict.md)（8c96905c）。此处的平移是稳定多项式中的分式变换，不假设旋转或尺度协变。

## 给同一批位置重新配量

题定实际磁切线任意正常数倍。$f$ 为非零非负有界紧支体窗，不必在首根以前。写 $\lambda_j=\lambda_j(f)$ 为降序正倒根，$\pi_j(a)=D_{af}\log\lambda_j(f)$，$a$ 是有界实位置函数，$\pi_j$ 是概率。约定 $\lambda_0=+\infty$。先取
$$
            \lambda_{k}>c>\lambda_{k+1},\qquad c>0 ,
$$
允许 $k=0$。给定非负有界 $a$ 和 $\Lambda>0$，有下面的带位置计数。

* 若 $\Lambda>c\|a\|_\infty$，置 $b=a/(\Lambda-ca)$，$N=\#\{i:\lambda_i(af)\ge\Lambda\}\le k$，则
$$
       \boxed{\qquad
            (N-j+1)_+\le
                 \sum_{i=j}^k(\lambda_i-c)\,\pi_i(b)
                                    \quad(1\le j\le k).
                      \qquad}                                      \tag{1}
$$
* 若 $0<\Lambda<c\operatorname {ess\,inf}_f a$，置 $b=a/(ca-\Lambda)$，$N=\#\{i:\lambda_i(af)>\Lambda\}\ge k$，则
$$
       \boxed{\qquad
            (j-N)_+\le
                 \sum_{i=k+1}^j(c-\lambda_i)\,\pi_i(b)
                                    \quad(j>k).
                      \qquad}                                      \tag{2}
$$
所有位置范围均可只在 $df$ 下取。两处若所数的根均与阈值严格分开且左边为正，则不等式严格。更强的版本是每个被计的根用下面的移动距离替代一。

例如令 $c\downarrow\lambda_{j+1}$ 或 $c\uparrow\lambda_{j-1}$，分别有
$$
 \boxed{\begin{aligned}
    L:=\lambda_j(af)>\lambda_{j+1}\|a\|_\infty
       &\ \Longrightarrow\
              1\le (\lambda_j-\lambda_{j+1})\,
                      \pi_j\left(\frac{a}{L-\lambda_{j+1}a}\right),\\
    L<\lambda_{j-1}\operatorname {ess\,inf}_f a,\quad j\ge2
       &\ \Longrightarrow\
              1\le (\lambda_{j-1}-\lambda_j)\,
                      \pi_j\left(\frac{a}{\lambda_{j-1}a-L}\right).
 \end{aligned}}                                                    \tag{3}
$$
第一行给上盖，第二行给下盖。对 $\lambda_j(af)=0$ 的情形不需该式。$a$ 可在每一个位置取不同值。

## 移动距离

给任意有上下正界的 $b$，沿实数 $u$ 读
$$
        M\left(\frac{b f}{u+c b}\right).
$$
在 $u=0$ 处只有 $k$ 枚正倒根大于一。向右全体角减小，分别到 $\lambda_i(bf/(u+c b))=1$ 的距离按 $i=1,\ldots,k$ 记为 $p_i>0$，降序。向左至 $-c\operatorname {ess\,inf}_f b$ 以前，角增加，按 $i=k+1,k+2,\ldots$ 将在这一段内到一的距离记作 $n_i>0$，升序。可只取给定的连续前缀，未到的留空。由单纯性、方向单调和全体正位置的严格增加，各穿越横截。则
$$
 \boxed{\begin{aligned}
      \sum_{i=j}^k p_i&\le\sum_{i=j}^k(\lambda_i-c)\pi_i(b),\\
      \sum_{i=k+1}^j n_i&\le\sum_{i=k+1}^j(c-\lambda_i)\pi_i(b)
                              &&(n_j\text{ 已定义}).
 \end{aligned}}                                                     \tag{4}
$$
第一段在 $u=1$ 处代入 (1) 所用的 $b$，恰为 $af/\Lambda$。第二段在 $u=-1$ 处代入 (2) 所用的 $b$ 亦然，且 $c\operatorname {ess\,inf}_f b>1$。所以 (4) 给 (1)–(2)，包括严格余量。若 $a$ 可为零，第一段先用 $a+\epsilon$ 再取极限。阈值取等时亦可从所计根数不减少的一侧移动阈值。

对 (2) 先取简单函数 $a$。在负段分母到零前，每个固定 $j$ 都能穿过，因为 $b$ 的最小值落在正质量的一份上，这份单独已有第 $j$ 枚正根（体窗次二次增长、偶性和实轴特征函数有界排除有限零点）。一般 $a$ 用简单函数逼近后直接传 (2)。也可在有限矩阵中读绝对值最小的 $j-k$ 枚负谱，未在 $u=-1$ 前穿过的各枚绝对值至少一。没有假定一般权到达分母奇点前一定穿完所有指定排名。

## 只有两枚变量

先在有限连通图分有限份 $f=\sum_m f_m$，对第 $m$ 份赋权 $b_m>0$。允许份有交集，法向均按该份读。正偶数 $N$ 趋无穷，写 $w_m=t+b_m s$。考虑稳定多项式
$$
         P_N(t,s)=E\prod_{m,x}
             \big[1+(c+\mathrm i\sigma_x f_m(x)/N)w_m\big]^N .
$$
它有实系数和常数项一。$t,s$ 在双上半面时，提出 $(1+c w_m)^N$ 后，剩余的剂量变量 $w_m/(1+c w_m)$ 仍在上半面；按倒剂量稿同一 Lee–Yang 检验非零。最高次齐次项是所有 $w_m^N$ 之积乘以非零常数，因沿 $s=0$ 此常数除去 $c$ 的总次幂即为 $M_N(f/c)$，$c$ 不是原来的倒根，充分晚非零。$M_N$ 指未平移时的正切多项式逼近，分份约定固定。

沿用倒剂量 (3) 的消去，得
$$
            P_N(t,s)=\det(I-T(tI+s B)),\qquad
            T=T^*,\qquad B\succ0 ,
                                                                    \tag{5}
$$
其中 $B$ 的谱就是 $b_m$ 的重复表。具体以 $t$ 的系数矩阵作单位，经合同变换，常数矩阵可逆，取其负逆作 $T$。$T$ 的全谱等于 $M_N(tf)$ 的有号倒根各减 $c$，因为
$$
        P_N(t,0)=(1+ct)^{\deg P_N}M_N\big(t f/(1+ct)\big).
$$
$P_N(0,1/u)$ 的根 $u$ 则是 $S=B^{1/2}T B^{1/2}$ 的特征值；在 $u>0$ 或 $-c\min b_m<u<0$ 上没有分母干扰。沿 $b$ 从常数一改为 $1+\epsilon b$，用的正是同一矩阵和 $I+\epsilon B$。若 $e_i$ 是 $T$ 的单位特征向量，所示特征值为 $\lambda_{i,N}-c$，则
$$
                         e_i^*B e_i=\pi_{i,N}(b).                   \tag{6}
$$
一方面特征值变动率是 $(\lambda_{i,N}-c)e_i^*B e_i$。另一方面直接在剂量 $(1+\epsilon b)/(u+c(1+\epsilon b))$ 作隐微分，得到 $(\lambda_{i,N}-c)\pi_{i,N}(b)$。这里 $\pi_{i,N}$ 按每份在原正切逼近中作乘法变动，所用特征值只需在所选排名附近单纯。

## 两个方向都取较小的特征值

用 $T_+$ 是 $T$ 的正部。因 $S\preceq B^{1/2}T_+ B^{1/2}$，$S$ 的正特征值逐排名至多为 $T_+^{1/2}B T_+^{1/2}$ 在正空间的特征值。两边正惯性都为 $k$。在这个空间取最小 $k-j+1$ 枚之和，再用 $e_j,\ldots,e_k$ 作为试验正交组及 (6)，得 (4) 首行。同样对 $-T$ 取负谱绝对值**最小**的 $j-k$ 枚之和，右侧的试验组是 $e_{k+1},\ldots,e_j$。原始负倒根减 $c$ 后绝对值大于 $c$，不会排在所选试验组前面。这就给 (4) 次行。

对每次试验，先取正切逼近极限，再取自由耗尽和实际切线。原给定的各个排名及在所用闭段内的移动根都由整函数的局部一致收敛传递。正向用正惯性固定，负向使用 $u=0$ 到最后一枚所取根稍远的紧区间，离分母零集正距。标记导数亦在单根附近收敛。有限份体窗再用简单函数在 $df$ 下本质一致逼近 $b$，按正上下界和倒根单调、齐次传递。由此未要求不同标共用同一张矩阵。
